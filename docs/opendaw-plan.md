# Building on openDAW

[openDAW](https://github.com/andremichelle/openDAW) is a next-generation web-based DAW, actively developed, AGPL-3.0. It already has the hard parts: professional timeline, audio/MIDI editing, instruments, effects, and a modern TypeScript codebase that runs in a browser - which means it can run on a Samsung tablet today, and be wrapped as a PWA or Android app.

## Why this advances us
- Years of DAW engineering we do not have to recreate: sample-accurate scheduling, editing model, devices, rendering.
- Web tech = tablet-ready, installable as a PWA, wrappable with Capacitor/Tauri for an Android package.
- AGPL-3.0: we can fork, modify, and share, provided our version stays open source under AGPL. Fine for a personal/community project; a commercial closed-source release would need a different arrangement.

## Plan
1. Luke forks andremichelle/openDAW on GitHub and selects the fork in the Muse GitHub App.
2. Muse customises the fork: Logic/Cubasis-style tablet layout, bigger touch targets, musical keyboard + chord pads, Logic stem/MIDI import flow, sampled piano.
3. Deploy as a PWA Luke installs on the Tab Ultra home screen; later wrap for APK via the cloud build.
4. Keep our prototype as the design reference and Logic Bridge companion as the import path.

## What stays ours
- Logic Bridge companion (Logic -> import package)
- Tablet-first UX layer and musician workflow (play/record/edit yourself)
- Android wrapper and cloud APK build
