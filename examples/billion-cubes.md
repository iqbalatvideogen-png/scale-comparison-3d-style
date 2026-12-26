# Worked example: "How tall is a billion of something?"

## User request

> "Make a 20-second Short like those 3D size-comparison channels: show how tall a stack of one billion sheets of paper would be next to things people know."

## Research first (values to verify before lock)

| id | value | source to cite | note |
|---|---|---|---|
| sheet | about 0.1 mm per sheet | manufacturer spec for 80 gsm office paper | thickness varies by paper weight; say "about" |
| stack | 1e9 x 0.1 mm = about 100 km | arithmetic from the row above | show the multiplication on screen |
| anchor | a person, about 1.7 m | rule of thumb | |
| tower | a 100-storey tower, about 400 m | rule of thumb (4 m per storey) | generic, not a named building |
| plane | typical airliner cruise altitude, about 10-12 km | aviation authority explainer | |

`scale_plan.py` flags person -> tower (x235) and tower -> stack (x250): add stepping stones (a 10-storey block at about 30 m; cruise altitude at about 11 km).

## Plan (9:16, 20 s)

| Time | Camera key | Picture | On screen |
|---|---|---|---|
| 0-2 | d 5 m | person beside a ream of paper | "1,000,000,000 sheets. How tall?" |
| 2-6 | d 30 m | stack rises past the person in instanced 'ream' blocks | counter in sheets |
| 6-10 | d 300 m | 10-storey block, 100-storey tower | labels with "about" |
| 10-15 | d 30 km | airliner at cruise altitude, small | "Planes fly here" |
| 15-20 | d 250 km | stack top, thin blue atmosphere band at the horizon | "about 100 km" + "1e9 x 0.1 mm" |

## Decisions

- Variation: Short Stack (vertical).
- Disclosure line in the description: thickness assumption and that the atmosphere band is illustrative.
