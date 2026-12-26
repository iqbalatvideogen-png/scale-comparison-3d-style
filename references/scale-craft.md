# Scale craft

## Why logarithmic camera distance

Perceived size change is proportional to the ratio, not the difference. If distance grows linearly from 4 m to 800 m, the first 1% of the move covers the x2 step from 4 m to 12 m and everything after looks static. Interpolating ln(d) gives equal time per x10, which matches how the viewer reads "bigger again".

```
d(t) = exp( lerp(ln d0, ln d1, ease(k)) )      k = (t - t0) / (t1 - t0)
```

Use one key per object (or per x3-x10). `scripts/scale_plan.py` distributes time in proportion to the decades between neighbours.

## Choosing reference objects

- The anchor must be something every viewer has stood next to: a person (about 1.7 m), a door (about 2 m), a car (about 4.5 m long), a bus, a house.
- Keep neighbour ratios <= x10 where possible, <= x30 always. Insert a stepping stone (a tree, a 10-storey block, a stadium) when the jump is larger.
- Avoid branded objects or famous buildings unless you have sourced the exact figure and convention.

## Honest units

- One unit system on screen. Put the other in the description.
- Rounded rule-of-thumb values say "about" (storey heights vary from about 3 m in housing to about 4 m in towers).
- State the convention: roof vs spire, mean vs equatorial diameter, nominal vs inflation-adjusted money.
- Money: a US $100 note is a known physical size; if you show a "$1 million cube" either compute its real volume from note dimensions and stack thickness (sourced) or label it "symbolic, not to scale".
- Volumes: say "cubic metres" once in full before using "m3".

## Instanced cubes

- One `InstancedMesh`; per-instance matrices updated in `renderAt(t)` from layer start times; scale to 0.0001 before a cube appears (not visible=false per instance, which is unsupported).
- Gaps (0.92 box in a 1.0 grid) let the eye count; drop-in with easeOutBack 0.45 s per cube, staggered by (x+z) x 8 ms inside a layer.
- Counter text must equal the number of visible cubes at every frame.

## Label collision

1. Project top and base of each object; compute projected height.
2. Sort by projected height, largest first.
3. For each, compute the label box; skip if it intersects an already placed box.
4. Fade by projected height (70-130 px ramp) and by whether the top is inside the frame.

## Pacing for a 60 s Short

0-3 s question + anchor; 3-45 s five objects at about 8 s each (enter, label, breathe); 45-55 s full line-up and the summary ratio; 55-60 s the one sentence.

## Recipes proven in the demo film (`examples/demo/demo.html`)

### Above and below zero: the section swing

Heights above a datum (sea level, ground) and depths below it cannot share the studio view: the floor hides
everything under y = 0. Swing to a section view instead:

1. Interpolate the camera direction from the studio direction `(-0.30, 0.20, 1)` to side-on `(0, 0.015, 1)`
   as a key property `s` (0..1) next to `d`, `x`, `y`.
2. Fade the floor grid alpha to 0 over `s` 0.15-0.65 (a `uAlpha` uniform), then fade in the section only
   once the swing is almost done (last 1 s). A section fading in mid-swing shows as skewed rectangles.
3. Build the section as flat `ShapeGeometry` in the plane z = 0: earth (one polygon under the land line and
   seabed) and water (a plane behind it, z = -20, vertex-colour gradient light at the surface, near-black at depth).
4. Draw the datum line and its label ("sea level") in the 2D overlay from projected points.
5. Say "simplified cross-section, true scale" on screen whenever the profile shape is schematic.

### Moving a copy of an object to compare it

Do not move a 3D mesh into a section: its base ellipse and back faces show. Build a flat silhouette from the
same mesh (min/max x per height band), draw it translucent `#E8F4FF` at 0.38 with a solid outline, `depthTest: false`.
Lift it 2.5 km (or 25% of its height) first, then travel and sink: the lift tells the viewer "this is a copy".
Mark the remaining gap with a dashed line at its top and a yellow bracket with the number ("about 2 km").

### Cold open in a log-camera film

Make `camAt(t)` piecewise: for `t < COLD` return the payoff framing (with a slow 1-2% drift so readcheck does
not flag a frozen stretch), and let the normal keys start at `COLD`. Every other state (ghost position,
section opacity) uses the same `t < COLD` branch. Cut with a 0.18 s white flash.

### Traps

- **Camera inside a huge object.** The camera sits at `target + dir * d`; with a mountain of radius 10 km,
  any key whose camera point lands inside the footprint shows a wall of rock. Check every key: distance from
  the camera to the object's centre must exceed its base radius (including ridge noise).
- **Empty travel frames.** Between a 400 m tower and an 8.8 km mountain 16 km away, linear x with log d leaves
  1-2 s of bare grid. Add an intermediate key where both the small object (or the "you" marker) and the
  flank of the big one are in frame.
- **Label pinned under the top edge.** The template skips labels whose object top is within 100 px of the
  safe top; raise the camera target y so the top sits below y = 200.
- **Peaks that read as domes.** A plain cone with noise looks like a pile. Use radius ~ (1 - h)^1.5, ridge
  noise on angle, flat shading and vertex colours rock `#6B6258` -> `#8E877E` -> snow `#EEF3F8` above ~62% height.
