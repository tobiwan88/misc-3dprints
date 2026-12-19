#!/usr/bin/env python3
"""Sliced Bambu Lab P1S projects (.3mf) from the SolidCraft STL exports.

    python3 track-a-cad/tools/print_plates.py [plate ...]

Plates, presets and spacing come from config print.p1s; per-part walls, infill, orientation and supports from
print.parts. Copies are placed in a grid, centred on the bed, then sliced with the Bambu Studio CLI. Every changed
process key is marked in different_settings_to_system so Studio keeps it when the project is opened.
Output: track-a-cad/out/plates/<plate>.3mf. Standard library only.
"""
import json
import math
import re
import struct
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents/skills/solidcraft-cad/scripts"))
import slice_mass as bs  # noqa: E402

PRINT = json.loads(bs.CFG.read_text())["print"]
PLAN = PRINT["p1s"]


def bounds(path):
    data = path.read_bytes()
    n = struct.unpack_from("<I", data, 80)[0]
    lo, hi = [math.inf] * 3, [-math.inf] * 3
    for i in range(n):
        v = struct.unpack_from("<12f", data, 84 + 50 * i)
        for k in range(1, 4):
            for a in range(3):
                lo[a] = min(lo[a], v[3 * k + a])
                hi[a] = max(hi[a], v[3 * k + a])
    return lo, hi


def transform(src, dst, d, mirror=False):
    """Move by d; with mirror, reflect X first (same bed face) and keep the triangles outward-facing."""
    data = bytearray(src.read_bytes())
    n = struct.unpack_from("<I", data, 80)[0]
    for i in range(n):
        off = 84 + 50 * i
        v = list(struct.unpack_from("<12f", data, off))
        if mirror:
            for k in range(4):
                v[3 * k] = -v[3 * k]
            v[6:9], v[9:12] = v[9:12], v[6:9]
        for k in range(1, 4):
            for a in range(3):
                v[3 * k + a] += d[a]
        struct.pack_into("<12f", data, off, *v)
    dst.write_bytes(bytes(data))


def slice_plate(name, entries, td):
    machine = bs.flatten("machine", bs.MACHINE)
    bed = [max(float(p.split("x")[i]) for p in machine["printable_area"]) for i in range(2)]
    gap = PLAN["gap_mm"]
    rows, profs = [], []
    for token, copies in entries:
        part, _, flag = token.partition(":")
        prof = PRINT["parts"][part]
        if not prof["supports"].startswith("none"):
            raise ValueError(f"{part}: this generator only lays out support-free parts")
        profs.append(prof)
        oriented = td / f"{part}_oriented.stl"
        bs.orient_stl(bs.OUT / f"{part}.stl", oriented, prof["orient"])
        if flag == "mirror":
            transform(oriented, td / f"{part}_m.stl", [0, 0, 0], mirror=True)
            oriented = td / f"{part}_m.stl"
        lo, hi = bounds(oriented)
        rows.append((part + ("_mirror" if flag else ""), oriented, copies, lo, [hi[a] - lo[a] for a in range(3)]))
    if len({(p["material"], p["walls"], p["infill_pct"]) for p in profs}) != 1:
        raise ValueError(f"{name}: parts need one material, wall count and infill")
    prof = profs[0]
    width = max(c * sz[0] + (c - 1) * gap for _, _, c, _, sz in rows)
    depth = sum(sz[1] for *_, sz in rows) + gap * (len(rows) - 1)
    origin = [(bed[0] - width) / 2, (bed[1] - depth) / 2]
    if min(origin) < PLAN["margin_mm"]:
        raise ValueError(f"{name}: does not fit with {PLAN['margin_mm']} mm margin: {origin}")
    files, y = [], origin[1]
    for label, src, copies, lo, size in rows:
        for i in range(copies):
            f = td / f"{label}_{i + 1}.stl"
            transform(src, f, [origin[0] + i * (size[0] + gap) - lo[0], y - lo[1], -lo[2]])
            files.append(f.name)
        y += size[1] + gap

    defaults = bs.flatten("process", PLAN["process"])
    process = defaults.copy()
    process.update(
        wall_loops=str(prof["walls"]),
        sparse_infill_density=f"{prof['infill_pct']}%",
        sparse_infill_pattern="gyroid",
        enable_support="0",
        enable_prime_tower="0",
        curr_bed_type="Textured PEI Plate",
    )
    for k, v in prof.get("process", {}).items():
        process[k] = v
    overrides = {k for k, v in process.items() if k != "curr_bed_type" and defaults.get(k) != v}
    process["different_settings_to_system"] = [";".join(sorted(overrides))]
    filament = bs.flatten("filament", PLAN["filament"][prof["material"]])
    if bs.MACHINE not in filament.get("compatible_printers", [bs.MACHINE]):
        raise ValueError(f"{name}: filament preset not compatible with {bs.MACHINE}")
    for kind, data in (("machine", machine), ("process", process), ("filament", filament)):
        (td / f"{kind}.json").write_text(json.dumps(data))
    out = f"{name}.3mf"
    subprocess.run([str(bs.BIN), "--load-settings", "machine.json;process.json", "--load-filaments", "filament.json",
                    "--arrange", "0", "--orient", "0", "--slice", "0", "--outputdir", str(td), "--export-3mf", out,
                    *files], cwd=td, check=True, timeout=1800, capture_output=True)
    (plate,) = json.loads((td / "result.json").read_text())["sliced_plates"]
    if plate["warning_message"]:
        raise ValueError(f"{name}: {plate['warning_message']}")
    if "Support" in plate["feature_type_times"]:
        raise ValueError(f"{name}: unexpected support toolpaths")
    with zipfile.ZipFile(td / out) as project:
        saved = json.loads(project.read("Metadata/project_settings.config"))
        if missing := overrides.difference(saved["different_settings_to_system"][0].split(";")):
            raise ValueError(f"{name}: unmarked process settings {sorted(missing)}")
        data = json.loads(project.read("Metadata/plate_1.json"))
        if sorted(o["name"] for o in data["bbox_objects"]) != sorted(files):
            raise ValueError(f"{name}: objects missing from the first layer")
        x0, y0, x1, y1 = data["bbox_all"]
        if min(x0, y0, bed[0] - x1, bed[1] - y1) < PLAN["margin_mm"]:
            raise ValueError(f"{name}: first layer too close to the bed edge")
        if not project.getinfo("Metadata/plate_1.gcode").file_size:
            raise ValueError(f"{name}: empty slice")
    (bs.OUT / "plates").mkdir(exist_ok=True)
    (td / out).replace(bs.OUT / "plates" / out)
    info = zipfile.ZipFile(bs.OUT / "plates" / out).read("Metadata/slice_info.config").decode()
    meta = dict(re.findall(r'<metadata key="(\w+)" value="([^"]*)"', info))
    mins, grams = float(meta["prediction"]) / 60, float(meta["weight"])
    print(f"PASS {out}: {', '.join(f'{c}x {t}' for t, c in entries)}, supports off, {grams:.1f} g, {mins:.0f} min")


def main(argv):
    plates = PLAN["plates"]
    if unknown := set(argv) - set(plates):
        sys.exit(f"unknown plates: {sorted(unknown)}")
    for name, entries in plates.items():
        if not argv or name in argv:
            with tempfile.TemporaryDirectory(dir=bs.OUT) as tmp:
                slice_plate(name, entries, Path(tmp))


if __name__ == "__main__":
    main(sys.argv[1:])
