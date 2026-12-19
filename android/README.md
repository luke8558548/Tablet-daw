# Android app

Kotlin + Jetpack Compose, tablet-first. Open this folder in Android Studio
to build and run on a Galaxy Tab Ultra (or any Android tablet, API 29+).

Phase 0 is the DAW shell: transport, track headers, timeline lanes.
Phase 1 adds the Oboe low-latency audio engine, stem/MIDI import, mixer,
and metronome, matching the working web prototype in `../prototype`.

Note: this skeleton was authored without a local Android SDK to compile
against, so expect a first-build tidy-up in Android Studio.
