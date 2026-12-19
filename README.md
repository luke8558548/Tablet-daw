# Tablet DAW

A Logic-inspired digital audio workstation for large Samsung Android tablets (Galaxy Tab Ultra class), built around a timeline, mixer, piano roll, and touch-first editing with S Pen support.

## The Logic question

Logic Pro project files (.logicx) use a proprietary, undocumented format, so no third-party app can faithfully open them with plugins, automation, and edits intact. This project targets the realistic interchange path instead:

- Import audio stems exported from Logic (WAV/AIFF), laid out as tracks
- Import standard MIDI files exported from Logic, opened in the piano roll
- Import tempo, time signature, and marker information where the export carries it
- Export stems and MIDI back out so a session can return to Logic on a Mac

## First milestone (MVP)

1. Project screen: create/open/save projects locally
2. Timeline: audio tracks, playhead, zoom, loop region, bar ruler
3. Playback engine: low-latency multitrack audio (Oboe/AAudio), metronome
4. Mixer: volume, pan, mute, solo per track
5. Import: WAV/AIFF stems and MIDI files via Android file picker
6. Piano roll: view and edit imported MIDI notes, basic synth playback

## Later

- Recording via USB audio interface, punch in/out
- Built-in effects: EQ, compressor, reverb, delay
- Automation lanes
- S Pen precision editing, keyboard shortcuts, DeX/windowed mode
- Cloud sync of projects

## Tech direction

- Kotlin + Jetpack Compose for UI
- Oboe (AAudio) for low-latency audio
- C++ audio engine via NDK for mixing and effects
- Room/SQLite for project metadata, plain files for audio

## What's in this repo

- `prototype/` - a working web DAW you can open today: import Logic stems and MIDI, multitrack playback, mixer, waveforms, metronome, piano roll.
- `companion/` - Logic Bridge: one command (or a watched folder) on the Mac turns a Logic project or export into a Tablet DAW import package.
- `android/` - the native tablet app skeleton (Kotlin + Compose), ready to open in Android Studio.
- `docs/roadmap.md` - phased plan.
