---
name: scale-comparison-3d-style
description: "Plans and renders 3D size and quantity comparison videos: objects lined up on a studio floor, a logarithmic camera pull-back so every x10 of scale takes equal screen time, familiar reference objects (a person, a bus, a house), instanced cubes for money, volume or counts, a live scale bar and honest units. Includes a planner script that turns a list of sizes into camera keys and checks ratios. Use when the user asks for a \"size comparison\", \"scale comparison\", \"how big is\", \"how much is a billion dollars\", \"MetaBallStudios-style\", \"RealData-style 3D comparison\", \"universe size comparison\", \"money visualised in cubes\", \"tallest buildings compared\" or \"volume comparison video\"."
---

# Scale Comparison 3D

Makes the viewer feel a number. A known object anchors the frame, the camera backs away on a logarithmic curve, and each new object arrives with its name and value. The method is built around honesty: one unit system, rule-of-thumb values labelled "about", a scale bar that is always correct, and the anchor never lost. `templates/scene.html` renders a 16 s sample (a person, 1,000 one-metre cubes, a house, a 10-storey block and a 100-storey tower).

## When to use

- "How big/tall/heavy/much is X" videos and Shorts.
- Money, population, volume, energy or data quantities that need a physical picture.
- Ranked line-ups (buildings, animals, moons, ships) on one ground plane.

## When not to use

- A single planet or black hole shot for mood: use `astrum-space-cinematic-style`.
- Bar charts, time series, maps of statistics: use `visual-capitalist-data-style`.
- Mechanical internals of one object: use `branch-education-cutaway-style`.
- Flat 2D infographic style: use `kurzgesagt-style`.

## Inputs

Ask once, batched:

| Input | Default |
|---|---|
| The quantity and the one sentence the viewer should leave with | required |
| Line-up items with values, units and sources | required; the skill researches if missing |
| Anchor object | an adult, about 1.7 m |
| Unit system | metric, with imperial in the description |
| Aspect and length | 16:9 + 9:16, 12-20 s per comparison |

## Workflow

1. **Data table.** Write `research/scale-table.csv` (`id,name,value,unit,source,convention`). Every value has a source and a measurement convention (height to roof or tip, mean diameter, nominal value). Values that are rules of thumb say "about". Send to `source-verification` if any row is contested.
2. **Plan.** Run `python3 scripts/scale_plan.py research/scale-table.csv --duration 16 --aspect 16:9`. It sorts items, prints ratios between neighbours, flags jumps larger than x30 (add an intermediate object), and emits log-spaced camera keys you paste into `CAM.keys`.
3. **Line-up layout.** Place objects left to right by size on one depth line, gaps of about 0.3 x the larger neighbour's width. The anchor stays at x = 0.
4. **Sample.** Edit `LINEUP`, `CAM` and the headline in `templates/scene.html`; render 10-20 s in both aspects. **Gate: style + sample approval.**
5. **Build** the full sequence: one scene per comparison chapter; reuse floor, lights and label code.
6. **Readability pass.** Run the `texts(t)` boxes through `video-quality-review`; no label overlaps, none outside safe areas.
7. **Sound** via `sound-design-mix` from `__scene.events` (names from the library SFX set, level in `gain_db`); **render** via `deterministic-canvas-engine`.
8. **Below zero?** Depths (ocean, mines, basements) need the section swing, not the studio floor: see `references/scale-craft.md`, "Above and below zero".

### Demo

`examples/demo/` holds a finished 43 s film, "Could the sea hide Everest?" (`demo-16x9.mp4`, `poster.jpg`, `preview.gif`). It shows the full method: a cold open on the payoff, a person -> house -> tower -> Everest log pull-back with the "you" marker, a swing to a true-scale ocean cross-section, and a translucent copy of Everest dropped into the deepest trench with the remaining gap bracketed ("about 2 km"). Captions in `cc.srt` carry the narration (no voice). Rebuild from the library root:

```bash
python3 tools/make_demo.py scale-comparison-3d-style --gl swiftshader --workers 2
```

## Style bible

**Template map** (`templates/scene.html`):

| Constant / function | What to change |
|---|---|
| `LINEUP` | objects: kind, height in metres, x position, label, value text |
| `CUBE_N`, `poseCubes(t)` | cube count and layer timing of the instanced assembly |
| `CAM.keys` (portrait and landscape arrays), `camAt(t)` | log-distance keys per aspect (paste from `scale_plan.py`) |
| `scaleBar()` | 1-2-5 bar; only change position, never the maths |
| `labels(t)`, `overlays(t)` | label collision, headline question, summary arithmetic |
| `SAFE` | picture safe area; `y1` stops above the caption band (16:9 y 900, 9:16 y 1480) |

**Stage.** Dark studio: background gradient `#0B0D10` -> `#1A1E24` -> `#0B0D10`. Floor `#13161A` with a decade grid: minor lines every 10^n m, major every 10^(n+1) m, where n follows camera distance; fade minor lines out across the last half of each decade so the grid never shimmers. Floor fades out radially at 2.6 x camera distance.

**Light.** Hemisphere `#DFE8FF`/`#20242B` at 1.1, warm key from front-left `#FFF1DC` 2.2, cool rim from back-right `#9CC4FF` 0.9. Soft radial contact shadow under every object (1.6 x footprint).

**Colour roles.** Anchor `#F2C14E` (always the warmest object), counted units `#4FA3FF`, neutral references `#D9D4CB` / `#AEB8C4`, accent text `#F2C14E`, body text `#F4F6F8`, secondary `#8D96A3`.

**Camera.** Distance interpolated in log space: `d = exp(lerp(ln d0, ln d1, ease(k)))` with easeInOutCubic between keys. One key per x3-x10 of scale. Look target rises to about 45% of the tallest visible object. Camera direction fixed (`(-0.30, 0.20, 1)` normalised) so the floor perspective stays familiar. Near/far planes scale with distance (near = 0.02 d, far = 30 d).

**Pacing.** Anchor alone >= 1.5 s. Each new object: enters frame, label fades in once its projected height > 70 px, holds >= 1.2 s before the next. Final hold >= 2.5 s with the summary ratio.

**Labels.** Name 32 px weight 600 white; value 28 px `#F2C14E` with "about" when rounded. Leader line 2 px from object top. Draw largest objects first and skip any label that would overlap an earlier one. Hide labels whose object top is out of frame. When the anchor shrinks below 40 px, replace its label with a yellow "you" marker that never disappears.

**Scale bar.** Bottom-right, vertical, 1-2-5 sequence, 160-380 px long, label like "10 m", caption "scale at subject". Always computed from the camera, never typed by hand.

**Instanced counts.** One `InstancedMesh`, 0.92 unit boxes (gaps show the count), filled layer by layer, 0.3 s per layer with an easeOutBack drop; a counter ticks in sync. Above ~100,000 units switch to a solid block with a grid texture and say so.

**Type.** Inter / Helvetica Neue / Arial. Headline 60-64 px weight 800. Number readouts 80 px weight 800.

**Sound.** Low tone in, one soft tick per instanced layer (rising pitch), long riser across the pull-back, a soft hit on the final reveal.

## Variations

1. **Daylight Plaza** - pale sky `#DDF9FA`, paving `#899FB2`, sunlit stone; for buildings and statues.
2. **Gold Vault** - black floor, gold cubes `#E6B34A` with stamped tops; for money ("$1 million per cube" must state the cube's real dimensions or say "symbolic").
3. **Cosmic Line-up** - pure black, reflective floor, spheres sorted by diameter with three-line labels (name, class, diameter); for moons and planets.
4. **Blueprint** - navy `#0E2A47` with white wireframe objects and dimension lines; for engineering sizes.
5. **Short Stack** - 9:16 only, vertical stacking of objects on top of each other with a running total; for heights.

## Quality checklist

- [ ] Every value has a source and a convention in `scale-table.csv`; rounded values say "about".
- [ ] Single unit system on screen; the scale bar matches the subject plane.
- [ ] No neighbouring ratio above x30 without an intermediate object.
- [ ] The anchor is visible or marked in every frame.
- [ ] Labels never overlap, never cut by frame edges; both aspects checked at 5+ times.
- [ ] Summary arithmetic is shown and correct (e.g. "400 m / 1.7 m = about 235").
- [ ] Deterministic: same frame on repeated seeks.

## Common mistakes

- Linear zoom: the first second covers everything and the rest drags. Use log distance.
- Comparing heights measured differently (to tip vs to roof). Pick one convention.
- Money cubes with an implied size ("a cube of cash") that is wrong. Compute it or call it symbolic.
- Lining objects in depth so perspective makes the far one look smaller. Keep one depth line.
- Too many objects: more than 6 in 20 s becomes a slideshow.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Floor grid flickers | Use `fwidth` antialiased lines and fade by decade as in the template. |
| Large objects clip | Raise far plane with distance; never fixed near/far. |
| Labels jump between decades | Hide by projected height with smoothstep ramps, not hard thresholds. |
| Tower top cut in final frame | Raise final target y and distance; check the 16:9 and 9:16 rails separately. |
| Blank WebGL frames in capture | Use SwiftShader flags; see `deterministic-canvas-engine`. |
| Frame fills with rock or wall mid pull-back | The camera point is inside a large object; add a key that keeps camera-to-centre distance above the base radius. |
| SFX inaudible in the mix | `gain` was given in dB; use `gain_db` (dB) or linear `gain` 0..1. |
| Labels or scale bar under the burned captions | Keep them above y 900 (16:9) / 1480 (9:16); see `SAFE` in the template. |

## Works with

- Receives from: `deep-topic-research`, `source-verification`, `story-architecture`.
- Hands to: `deterministic-canvas-engine`, `sound-design-mix`, `video-assembly-render`, `video-quality-review`.
- Siblings: `visual-capitalist-data-style` (charts), `astrum-space-cinematic-style` (cosmic mood shots), `kinetic-typography-style` (number-led Shorts).

References: `references/scale-craft.md`. Script: `scripts/scale_plan.py`. Example: `examples/billion-cubes.md`.
