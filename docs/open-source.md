# Open-source building blocks

We should not reinvent the audio engine, MIDI, or instruments. Survey of what exists and how it fits a Logic-style tablet DAW for a playing/recording musician:

## Full DAWs (desktop; reference and possible cores)
- **Tracktion Engine** (C++, JUCE-based, GPLv3 or commercial licence): a real DAW engine - multitrack audio/MIDI, plugins, automation, rendering - designed to be embedded in other apps. The strongest candidate core if we go native C++; Android is a JUCE target, though tablet UI would still be ours to build.
- **Ardour** (GPL): full professional DAW for Linux/macOS/Windows. Not Android, and not designed for embedding, but a reference for editing behaviour.
- **LMMS** (GPL): desktop DAW with piano roll and built-in instruments; good reference for MIDI editing, not a tablet core.
- **Zrythm** (AGPL): modern desktop DAW; reference for UI ideas.

## Engines and libraries (the practical reuse path)
- **Oboe** (Apache-2.0, Google): low-latency Android audio (AAudio/OpenSL). The standard choice for the native app.
- **JUCE** (GPLv3/commercial): cross-platform audio app framework; pairs with Tracktion Engine.
- **FluidSynth** (LGPL): SoundFont synthesiser - real sampled piano/keys/strings from .sf2 files, embeddable on Android.
- **sfizz** (BSD-2): SFZ sample player for high-quality sampled instruments.
- **Surge XT / Dexed** (GPL): open-source synths; reference or future plugin-style instruments.
- **Tone.js** (MIT): Web Audio framework; candidate to replace hand-rolled synth code in the prototype.
- **WebAudioFont / soundfont-player** (MIT-ish): sampled instruments in the browser prototype.

## Recommendation
1. Prototype: keep our Logic-style UI; add sampled instruments (SoundFont) for a real piano/keys feel.
2. Native Android: Kotlin/Compose UI + Oboe engine + FluidSynth/sfizz instruments + our own MIDI editor model. Evaluate Tracktion Engine if plugin hosting and deep editing become priorities, noting GPL obligations.
3. Avoid forking a desktop DAW wholesale: none target Android tablets, and their UIs assume mouse/keyboard.
