# Tablet DAW UX research — what to borrow, in what order

Date: 2026-12-20. For: our openDAW fork (web/PWA, touch, 14.6" Galaxy Tab Ultra,
landscape). User: a musician who plays, records, and edits his own parts; wants
simple, Logic-like; explicitly does **not** need session-musician/autoplay
features. Clean-room only: borrow patterns and layout ideas, never assets,
icons, sounds, or exact trade dress.

Sources consulted: Sound On Sound / MusicTech / MusicRadar reviews of Cubasis 3
and Logic Pro for iPad, Apple Support gesture guides for Logic Pro for iPad,
GarageBand iPad guides, FL Studio Mobile / BeatMaker 3 / Zenbeats comparisons,
Logic Pro desktop main-window references. URLs at the end.

---

## 1. The one-sentence lesson from every good tablet DAW

**One main canvas (tracks), one bottom area that swaps (editor / mixer /
keyboard / pads), one left column for the selected track, and everything else
hidden until asked for.** Cubasis, Logic Pro for iPad, and GarageBand all
converge on this. openDAW currently has four competing panel systems
(Browser / Mixer / Editor / Devices as edge tabs) plus duplicate entry points —
that, more than size, is why it feels "scary to navigate."

Logic Pro for iPad's structure is the clearest template:

- **Control Bar** along the top: transport + displays + settings.
- **Tracks area** (or Live Loops) as the main canvas.
- **View Control Bar** along the bottom: toggles Browser/Inspector on the left,
  and three centre buttons choose what fills the lower area — Plug-ins, Mixer,
  or Editor (piano roll / audio editor, chosen by selected region type).
- **Play Surfaces** button at the right of that bar: keyboard, drum pads,
  chord strips, fretboard — docked below, resizable by dragging the bar.
- Double-tap the View Control Bar = back to just Tracks (the "panic button"
  for clutter). Drag the resize handle to grow/shrink the lower area; drag all
  the way down to close it.

Cubasis is the same idea in Cubase clothes: timeline + track list centre,
inspector left, panel/transport buttons top and bottom, pop-up keyboard that
switches to chord/drum pads, mixer that drags up to full screen with three
channel-width zoom presets. Reviewers consistently praise it as "crowded but
not cluttered" because icons are clear **and labelled**.

GarageBand is the simplicity extreme: pick an instrument, it fills the screen
as a Touch Instrument, record, then arrange. Almost no visible DAW chrome
while playing. The lesson for us is not its autoplay/Smart features (Luke
doesn't want them) but its **mode clarity**: you are always obviously either
*playing*, *arranging*, or *editing*, and the screen shows only that job.

FL Studio Mobile / BeatMaker 3 / Zenbeats are pattern/pad-first grooveboxes.
Useful borrowings: big velocity-sensitive pads, step sequencer as a bottom
panel, piano roll as a full-screen mode. Their weakness for Luke: song
arrangement and recording real parts are secondary. We should stay
timeline-first like Cubasis/Logic, with pads/keyboard as play surfaces.

## 2. Layout blueprint for our fork (14.6" landscape)

```
┌────────────────────────────────────────────────────────────────┐
│ Control bar: [Library][Inspector]  ⏮ ▶ ● ⏹ ⟳ │ LCD │ [Undo]  │
│              view buttons left, transport centre, tools right  │
├──────────┬─────────────────────────────────────────────────────┤
│ Inspector│ Ruler: bars/beats + yellow cycle strip              │
│ (selected│ Track headers │ Regions on lanes                    │
│  track)  │ (colour, icon,  │ (rounded, coloured, waveform/     │
│          │  name, M S R,   │  MIDI notes inside)               │
│          │  vol, pan,      │                                   │
│          │  meter)         │                                   │
├──────────┴─────────────────────────────────────────────────────┤
│ View bar: [Keyboard][Pads]   [Editor][Mixer][Instrument]  [⌄]  │
├────────────────────────────────────────────────────────────────┤
│ Bottom area (one at a time, drag to resize, swipe down close): │
│  Piano roll  OR  Mixer  OR  Keyboard/pads  OR  Instrument UI   │
└────────────────────────────────────────────────────────────────┘
```

Rules that make it feel simple:

1. **Only one bottom panel at a time.** Opening Mixer closes Editor, etc.
   (Logic iPad does exactly this.) Simultaneous Editor+Devices+Mixer squeezes
   the timeline to a band — seen in our browser test.
2. **A visible way back to "just tracks."** A labelled Tracks button and/or
   double-tap the view bar. Users forgive complexity if escape is obvious.
3. **Labels on every primary button.** Icon-only 16px toolbars with hover
   tooltips are undiscoverable on touch (our test confirmed). Cubasis's
   clarity comes from icon+label. Minimum ~48px touch targets, ~56px for
   transport.
4. **No duplicate entry points.** One Add Track button (big `+` above track
   headers, Logic-style), one place to open the keyboard, one mixer button.
   Delete the mid-timeline duplicate "Add instrument / Add audio track" and
   the edge-tab panel system on touch.
5. **Clean start screen.** New Project / Open / recent songs only; community,
   templates, sponsors, system checks behind a secondary tab. (Pass 2b did
   this; keep it.) Branded loading screen with progress text instead of a
   black screen with a tiny spinner — first paint currently looks hung.
6. **Use the 14.6" width.** Inspector (~300px) + tracks can coexist with a
   bottom panel open. Don't design for phone; design for this tablet, with
   graceful shrink. UI scale presets (Cubasis) beat one fixed huge size:
   Comfortable / Large, remembered.

## 3. Logic Pro visual language (desktop + iPad)

What actually reads as "Logic" at a glance, in order of recognisability:

1. **Dark neutral grey chrome.** Backgrounds are desaturated greys
   (~#2a2a2c panels, ~#1e1e20 canvas, ~#3a3a3c raised buttons), white/light-grey
   text, one restrained accent. Colour is reserved for tracks/regions and
   state (red record, yellow cycle, green play/meter). Our pass 1 grey shell
   is right; keep killing blue tints and coloured chrome.
2. **Centred transport + LCD.** Play/Record/Stop/Cycle grouped centre-top;
   beside them an inset, slightly darker LCD panel with large monospaced-ish
   numerals: bar/beat big, then tempo, time signature, key, each with a tiny
   caption (BAR, BEAT, TEMPO…). Drag vertically on a value to change it;
   tap to type. Pass 3's LCD is the right move — make numerals the biggest
   text on screen.
3. **Track headers.** Left column, one row per track: colour chip/bar, icon,
   name, then **M** (mute, amber when on), **S** (solo, yellow/green),
   **R** (record-enable, red), input-monitor **I** on audio tracks, a slim
   volume slider with the level meter inside its track, pan knob. Selected
   track header is visibly lighter with an accent edge. Logic iPad lets you
   swipe across a header to reveal quick mixing controls — a nice touch
   pattern if space is tight, but on 14.6" just show M/S/R + volume.
4. **Regions.** Rounded rectangles, filled with the track colour at moderate
   saturation, darker title strip or name at top-left inside, waveform (audio)
   or note dashes (MIDI) drawn inside in a lighter shade. Selected region:
   brighter + light outline. Muted region: greyed/desaturated. Loop repeats
   show as repeated segments with small notches. This coloured-region look is
   half of "feels like Logic."
5. **Ruler + cycle.** Bar numbers on a ruler above lanes; the **cycle area is
   a yellow strip** in the ruler (drag to set, tap to toggle). Playhead is a
   thin light line with a small triangle/flag at top. Double-tap ruler =
   play from there (Logic iPad gesture; we should adopt it).
6. **Inspector left, Library far-left.** Inspector shows selected region
   parameters on top (quantize, transpose, velocity, gain, loop, mute) and
   the selected track's channel strip below (instrument slot, inserts, sends,
   pan, fader, meter). Library is a searchable patch browser with categories
   and audition-on-tap. Both toggle from the control bar; only one left panel
   at a time on smaller widths.
7. **Mixer as bottom drawer.** Wide channel strips, full (untruncated) names,
   big faders with long travel, pan knobs, mute/solo/record, meter bridge,
   insert/send slots as labelled rows. Cubasis's three mixer zoom levels are
   worth copying: strips get wider, not just taller.
8. **Plain musical language.** "Software Instrument", "Audio", "Piano Roll",
   "Cycle", "Count-in", "Quantize 1/16". Avoid developer terms in the touch
   UI ("Devices", "Soundfont", "SHUFFLE 60", sample-rate/memory readouts,
   latency toasts during normal use). Status should read "Ready" /
   "Piano downloaded", not "48k · 32.0ms · 71/91M".

## 4. Touch gestures worth adopting (Logic iPad / Cubasis consensus)

| Gesture | Action | Why |
|---|---|---|
| Pinch horizontally on tracks | Zoom time, anchored under fingers | Universal; mouse-wheel zoom doesn't exist on touch |
| Pinch vertically on tracks | Zoom track height | Same |
| Two-finger drag / drag empty lane | Scroll arrangement | One-finger drag is for regions |
| Tap region | Select (+ show inspector/editor context) | |
| Drag region | Move, snap to bar/beat (snap menu: Bar/Beat/1-16/Off) | Snap default on, clearly shown |
| Drag region edges | Trim; touch-and-hold trim handle auto-zooms (Logic iPad) | Solves fat-finger trimming elegantly |
| Double-tap empty lane | Create MIDI region there + open piano roll | Replaces undiscoverable double-click |
| Double-tap ruler | Play from there / stop | Fast navigation while recording |
| Drag ruler cycle strip | Set loop; tap cycle button toggles | Core recording workflow |
| Long-press region/note | Context menu (duplicate, split, delete, quantize…) | Touch equivalent of right-click |
| Drag bottom-panel handle | Resize panel; drag fully down to close; tap handle toggles default/max | Logic iPad pattern |
| Double-tap view bar | Close all panels, back to tracks | Clutter escape hatch |
| Swipe across track header | Reveal quick volume/pan (optional) | Logic iPad; only if header space is tight |
| Drag vertically on LCD value | Change tempo/bar position | Logic desktop pattern, works great on touch |

Also: **undo must be a big, always-visible button** (with redo), not buried in
a menu. Every tablet DAW keeps undo top-level; touch editing makes mistakes
cheap to make and must make them cheap to fix. Cubasis adds undo history;
a simple undo/redo pair is enough for us.

## 5. Play surfaces: keyboard and pads

This is Luke's core workflow (play/record his own parts), so it deserves the
most polish.

**Keyboard (Logic iPad Play Surface / GarageBand / Cubasis):**
- Docked full-width along the bottom, resizable height; ~2–2.5 octaves on
  14.6" with white keys ≥55px wide. Note names on C keys (and optionally all
  white keys) — never computer-key letters.
- **Auto-connected to the selected/armed track, always.** No connect icon, no
  silent-until-configured state. Header of the surface shows "Playing:
  <track name>" and follows track selection (pass 3 does this — keep it).
- Velocity from touch position on the key (lower = louder, GarageBand-style)
  since tablets have no pressure; multi-touch chords must work.
- Big Octave −/+ and Sustain (toggle + momentary) buttons; pitch-bend/mod
  strips at the left edge are a later nicety.
- Optional scale lock (highlight/lock to key) as a toggle, off by default —
  helpful, not session-musician territory.
- Glissando/scroll behaviour: sliding across keys plays notes (default);
  a separate octave shift handles range. Don't scroll the keyboard under a
  playing finger.

**Chord pads / chord strips (GarageBand Smart Piano, Logic Chord Strips,
Cubasis chord pads):** one strip/pad per chord in the song key, tap = chord,
swipe = arpeggiate/strum. Luke liked chord pads in the prototype. Implement
as an alternative play surface tab: Keyboard | Chord Pads | Drum Pads.
Chords derived from project key (I–vi–IV–V etc. plus common borrowings),
recordable as normal MIDI notes.

**Drum pads (BeatMaker 3 / FL Mobile / Cubasis):** 4×4 grid, large pads,
velocity by touch height/position, note-repeat toggle with rate (1/8, 1/16,
triplets), pad labels (Kick, Snare…). One tap from the view bar when a drum
track is selected; auto-switch surface to match selected track type
(drum track → pads, instrument track → keyboard) with manual override.

## 6. Piano roll editing on touch

Current state (browser test): ~10 pitch rows visible, ~15px key strip,
double-click to create region/note, cryptic inspector tabs. Target behaviour,
from Cubasis/Logic iPad/FL Mobile consensus:

- **Bottom panel, tall:** at least ~40% of screen height by default, drag to
  full screen. Row height ~28–36px so a finger can hit a pitch; pinch in the
  key gutter zooms row height, pinch on grid zooms time.
- **Playable key gutter** on the left (~64px wide) with note names on C's;
  tapping a key auditions that pitch and selects notes on that row.
- **Tap empty grid = add note** (snapped, length = last-used length),
  **tap note = select + audition**, **drag note = move** (pitch/time, with
  audible feedback per row), **drag right edge = length**, **long-press note
  or double-tap = delete** (with undo). No double-tap-to-create requirement.
- **Tools as big labelled buttons:** Draw / Select / Erase, plus Quantize
  (1/16 default), Snap menu, Velocity. Marquee select via Select tool drag.
- **Velocity lane** below with draggable stems; dragging across paints
  velocities. Selected notes' velocity adjustable with one big slider too.
- **Same zoom/scroll as timeline** so playhead and region line up between
  tracks and editor; editor ruler mirrors cycle strip.
- Note colour = track colour; velocity shown as brightness; note name inside
  note when it fits.
- A **"+ MIDI region"** button when no region is selected, instead of
  instructional text only.

## 7. Instrument library / picker

Current pain: dense 131-item list, cryptic names, 47 "Untagged", pianos hidden
under "Soundfont", clicking a name creates the track before OK (Cancel
semantics unclear), big downloads with no % progress.

Target (Logic Browser / GarageBand instrument picker / Cubasis MediaBay):

- **Categories in plain language first:** Piano, Electric Piano, Organ,
  Strings, Bass, Guitar, Drums, Synth, Other. A short "Favourites/Recent"
  row on top. Search box prominent.
- **Large tiles/rows** (≥56px) with friendly name, type, and size if a
  download is needed ("57 MB — downloads once"). Hide internal names/tags
  ("SF", "KW", "Vaporisateur" can stay as the synth's name, but file sizes
  and tag counts shouldn't dominate).
- **Tap = audition** (plays a short phrase/chord through the preview
  keyboard), **Add button = create track**. Nothing is created until Add;
  Cancel truly cancels.
- **Download progress with % and Cancel**, and a plain message when done.
  Cache aggressively (proxy edge-cache already helps); show a small
  "downloaded" tick so repeat use feels instant.
- Default new instrument track = a good piano, ready to play, if the user
  just taps Add Track → Instrument. Zero-config first sound matters more
  than choice (GarageBand lesson).

## 8. Recording workflow (musician-first)

The loop Luke will repeat: arm track → count-in → play over cycle → stop →
edit → next track. Make each step one tap:

1. Selecting an instrument track auto-arms it (R lights red); audio track
   shows input + monitor toggle + level meter + tuner for guitar/bass.
2. **Count-in** toggle and **metronome** toggle as labelled control-bar
   buttons; click volume in settings, not a menu dive.
3. **Cycle recording:** with cycle on, each pass creates a take; afterwards
   pick/keep takes (Logic take folders simplified: list of takes, tap to
   audition, keep one). Even "last take wins + undo" is acceptable v1 if
   takes are listed honestly.
4. Record button is big, red, in the transport; pressing it during playback
   punches in. Stop returns playhead to cycle start (Logic behaviour).
5. After stopping, the new region is selected and the piano roll (MIDI) or
   audio editor is one tap away — or opens automatically if it was open.
6. **Capture/retrospective record** (Logic "Capture Recording"): if he played
   something great without recording, one button recovers the last played
   MIDI. High delight, moderate effort; later phase.
7. USB/Bluetooth MIDI keyboard and audio interface just work when plugged
   in, with a plain toast ("MIDI keyboard connected") — no settings hunt.
   (Web MIDI in Chrome on Android supports this; keep it tested.)

## 9. Mixer and instrument editing

- Mixer = bottom drawer (section 3.7). Per strip: name, colour, pan, big
  fader, meter, M/S/R, and one **"Sound"** button opening the instrument.
- Instrument/device panel: **macro controls first** (Logic Smart Controls /
  GarageBand track settings): Volume, Tone/Filter, Reverb, Delay, plus
  preset name and prev/next preset arrows. Full synth parameters behind an
  "Edit" button. Dense grids of tiny numeric fields (current Devices panel)
  are the opposite of tablet-friendly.
- Effects as labelled slots (EQ, Reverb, Delay, Compressor) with simple
  large-knob editors; presets before parameters.

## 10. Prioritised implementation list for the fork

Ranked by impact/effort for Luke's workflow. Effort: S = CSS/small change,
M = focused feature, L = layout surgery.

### Tier 1 — do next (high impact, small/medium effort)
1. **One bottom panel at a time + labelled view bar** (Editor/Mixer/Keyboard/
   Pads/Instrument) with drag-resize and double-tap-to-tracks escape. (M)
   Kills the four-panel-system confusion in one move.
2. **Remove duplicate entry points on touch**; single big `+` Add Track
   (Instrument / Audio / Drums choices); hide edge tabs. (S–M)
3. **Instrument picker: plain categories, Piano first, tap=audition,
   Add=create, download % + cancel.** (M) Directly fixes a tested pain.
4. **Piano roll touch pass:** taller rows, playable labelled key gutter,
   tap-to-add note, drag move/resize, long-press delete, big Quantize/Snap/
   tool buttons, "+ MIDI region". (M)
5. **Track headers complete:** colour, icon, name, M/S/R, volume slider with
   meter, pan; selected state obvious. (M; pass 3 started M/S/R sizing.)
6. **Regions Logic-styled:** rounded, track-coloured, name + waveform/notes
   inside, selected/muted states; yellow cycle strip; double-tap ruler to
   play. (S–M, mostly rendering/CSS.)
7. **Big always-visible Undo/Redo** in control bar. (S)

### Tier 2 — soon after
8. **Chord pads + drum pads play surfaces** with auto-switch by track type,
   velocity-by-touch-position, note repeat for drums. (M)
9. **Pinch zoom** (time + track height) and two-finger scroll in tracks and
   piano roll; trim-handle auto-zoom. (M)
10. **Inspector left panel:** region quantize/transpose/velocity + channel
    strip summary; Library as the picker in a left panel. (M)
11. **Mixer drawer polish:** wide strips, full names, big faders, zoom
    presets. (S–M)
12. **Smart Controls-style instrument panel:** macros + preset prev/next,
    full edit behind a button. (M)
13. **Recording loop polish:** auto-arm on select, count-in/metronome
    labelled toggles, stop-returns-to-cycle-start, takes list. (M)
14. **Branded loading screen + plain-language status** ("Ready"), hide
    engineer readouts/toasts on touch. (S)
15. **UI scale presets** (Comfortable/Large) instead of one fixed size. (S)

### Tier 3 — later / nice-to-have
16. Capture retrospective MIDI recording. (M)
17. Markers/sections lane (Intro/Verse/Chorus) with tap-to-jump. (M)
18. Scale lock on keyboard; pitch/mod strips. (S–M)
19. Step sequencer bottom panel for drums. (M–L)
20. Logic import front door: "Import from Logic" (stems+MIDI) as a start-
    screen and Add Track option, using the Logic Bridge packages. (M)

### Explicitly not borrowing
- Live Loops / clip-launching grids, autoplay/Smart Instruments that play
  for you, session-player features (Luke: "I like to play, record, edit
  myself"). Chord pads are fine — he still plays them.
- Phone-first compromises; this is a 14.6" tablet app.
- Icon-only toolbars, hover-dependent UI, right-click-dependent editing.

## 11. Sources

- Cubasis 3 reviews: https://musictech.com/reviews/digital-audio-workstations/steinberg-cubasis-3/
  · https://www.musicradar.com/reviews/steinberg-cubasis-3
  · https://www.soundonsound.com/reviews/steinberg-cubasis-3
- Logic Pro for iPad review: https://www.soundonsound.com/reviews/apple-logic-pro-ipad?amp
- Logic Pro for iPad gestures (Apple Support):
  https://support.apple.com/en-au/guide/logicpro-ipad/lpip05674184/1.1/ipados/17.0
  · https://support.apple.com/en-au/guide/logicpro-ipad/lpipded6da0f/3.3/ipados/26
- Logic Pro for iPad tips: https://www.musicradar.com/news/logic-pro-ipad-tips
- GarageBand iPad guides: https://www.audeobox.com/learn/garageband/making-beats-on-ipad-garageband/
  · https://www.macworld.com/article/673087/how-to-use-garageband-on-iphone-ipad.html
- Tablet DAW comparisons: https://www.verygoodindustries.com/guides/daw-vs-groovebox/
  · https://www.musicianwave.com/best-samplers-for-ios-and-android/
- Logic Pro main window reference: https://marbble.dev/guide/the-main-window/
  · https://www.cosmiclearn.com/logicpro/workspace-overview.php
