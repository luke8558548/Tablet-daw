# Logic Bridge (companion)

One button on the Mac side: turn a Logic session into a Tablet DAW import package.

## Quick start

```sh
# Package the media inside a Logic project
python3 logic_bridge.py "/path/to/Song.logicx"

# Or package a folder you exported from Logic (recommended for full renders)
python3 logic_bridge.py ~/Music/SongStems

# Or leave it watching: every new export folder gets packaged automatically
python3 logic_bridge.py --watch ~/LogicExports
```

Packages land in `~/TabletDAWImports/<Song>.tabletdaw/` with `stems/` and a `manifest.json`. Copy that folder to the tablet (USB, Drive, AirDrop-style share) and import it in Tablet DAW.

## Honest limits

- `.logicx` is proprietary. Extracting its package gets recorded/imported audio and MIDI, not plugin instruments, automation, or edit decisions.
- For the full sound, bounce in Logic first: **File > Export > All Tracks as Audio Files** and **File > Export > Selection as MIDI File**. The bridge then packages that export in one step, and `--watch` makes it automatic.
- `--open-in-logic` opens the project in Logic Pro so the export is one menu away. Automating Logic's export dialogs is fragile across versions, so it is not faked.
