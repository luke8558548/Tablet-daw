#!/usr/bin/env python3
"""Logic Bridge: one-button Logic -> Tablet DAW import package builder.

Usage:
  python3 logic_bridge.py "/path/to/Song.logicx" --out ~/TabletDAWImports
  python3 logic_bridge.py --watch ~/LogicExports --out ~/TabletDAWImports

What it does, honestly:
- A .logicx file is a package (folder). This tool extracts the audio and
  MIDI media stored inside it and builds an import package: stems/ plus a
  manifest.json the DAW reads. That covers recorded audio and imported
  media, but NOT plugin instruments, automation, or edits, which only
  Logic itself can render.
- For a full render, bounce in Logic first (File > Export > All Tracks as
  Audio Files, plus File > Export > Selection as MIDI File), then point
  this tool at that export folder: it packages the stems + MIDI the same
  way. --watch does this automatically whenever a new export folder lands.
- --open-in-logic opens the project in Logic Pro on macOS so the export
  step is one menu away. Full UI automation of Logic's export dialogs is
  version-dependent and deliberately not faked here.
"""
import argparse, json, shutil, subprocess, sys, time
from pathlib import Path

AUDIO = {".wav", ".aif", ".aiff", ".caf", ".mp3", ".m4a", ".flac"}
MIDI = {".mid", ".midi"}

def collect(source: Path):
    files = []
    for p in sorted(source.rglob("*")):
        if p.is_file() and p.suffix.lower() in AUDIO | MIDI:
            # Skip Logic's internal backup/alternate takes noise where obvious
            if any(part in {"Alternatives", "Backups"} for part in p.parts):
                continue
            files.append(p)
    return files

def build_package(source: Path, out_root: Path) -> Path:
    name = source.name.removesuffix(".logicx") or "Untitled"
    pkg = out_root / f"{name}.tabletdaw"
    stems = pkg / "stems"
    stems.mkdir(parents=True, exist_ok=True)
    tracks, seen = [], {}
    for p in collect(source):
        dest_name = p.name
        if dest_name in seen:  # de-duplicate identical filenames
            seen[dest_name] += 1
            dest_name = f"{p.stem} ({seen[dest_name]}){p.suffix}"
        else:
            seen[dest_name] = 1
        shutil.copy2(p, stems / dest_name)
        tracks.append({
            "name": p.stem,
            "file": f"stems/{dest_name}",
            "kind": "midi" if p.suffix.lower() in MIDI else "audio",
            "source_path": str(p.relative_to(source)) if p.is_relative_to(source) else str(p),
        })
    manifest = {
        "format": "tabletdaw-import/1",
        "project": name,
        "created_from": str(source),
        "tracks": tracks,
        "notes": "Audio/MIDI extracted or packaged for Tablet DAW. Plugin instruments, automation and edits require a bounce/export inside Logic Pro.",
    }
    (pkg / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(f"Built {pkg} with {len(tracks)} track file(s)")
    if not tracks:
        print("No audio/MIDI found. In Logic: File > Export > All Tracks as Audio Files, then run this on the export folder.")
    return pkg

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", nargs="?", help=".logicx package or Logic export folder")
    ap.add_argument("--out", default=str(Path.home() / "TabletDAWImports"))
    ap.add_argument("--watch", metavar="DIR", help="watch a folder and package new exports automatically")
    ap.add_argument("--open-in-logic", action="store_true", help="open the project in Logic Pro first (macOS)")
    args = ap.parse_args()
    out = Path(args.out).expanduser()
    if args.watch:
        watch = Path(args.watch).expanduser(); watch.mkdir(parents=True, exist_ok=True)
        print(f"Watching {watch} - drop Logic export folders or .logicx packages here. Ctrl-C to stop.")
        done = set()
        while True:
            for item in sorted(watch.iterdir()):
                if item.is_dir() and item.name not in done:
                    time.sleep(2)  # let the export finish writing
                    build_package(item, out); done.add(item.name)
            time.sleep(3)
    if not args.source:
        ap.error("give a .logicx package or export folder, or use --watch")
    source = Path(args.source).expanduser()
    if not source.exists():
        sys.exit(f"Not found: {source}")
    if args.open_in_logic and sys.platform == "darwin":
        subprocess.run(["open", "-a", "Logic Pro", str(source)], check=False)
        print("Opened in Logic Pro. Export all tracks + MIDI, then package that folder.")
    build_package(source, out)

if __name__ == "__main__":
    main()
