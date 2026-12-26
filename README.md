# 3D Scale Comparison

> Size, volume and money-at-scale comparisons in lit 3D with tracking cameras.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Explainer animation styles). Version 1.3.1.

Plans and renders 3D size and quantity comparison videos: objects lined up on a studio floor, a logarithmic camera pull-back so every x10 of scale takes equal screen time, familiar reference objects (a person, a bus, a house), instanced cubes for money, volume or counts, a live scale bar and honest units. Includes a planner script that turns a list of sizes into camera keys and checks ratios. Use when the user asks for a "size comparison", "scale comparison", "how big is", "how much is a billion dollars", "MetaBallStudios-style", "RealData-style 3D comparison", "universe size comparison", "money visualised in cubes", "tallest buildings compared" or "volume comparison video".

## Demo film

[![Could the sea hide Everest?](examples/demo/preview.gif)](examples/demo/demo-16x9.mp4)

**Could the sea hide Everest?**: A log pull-back from one person to Mount Everest, then a turn below sea level shows the deepest trench would cover the summit with about 2 km of water.
43 s · 16:9 · no narration, the script is shown as captions (CC) · [watch the full film](examples/demo/demo-16x9.mp4) · [captions file](examples/demo/cc.srt) · [poster](examples/demo/poster.jpg)

The film is rendered entirely from code by this skill ([`demo.html`](examples/demo/demo.html)). Rebuild it from the
central repository with `python3 tools/make_demo.py scale-comparison-3d-style`.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/scale-comparison-3d-style.git ~/.claude/skills/scale-comparison-3d-style
```

Project-only install: clone into `<your-project>/.claude/skills/scale-comparison-3d-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `scale-comparison-3d-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the scale-comparison-3d-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  billion-cubes.md
  demo/
    cc.srt
    demo-16x9.mp4
    demo.html
    demo.json
    poster.jpg
    preview.gif
    readcheck.json
references/
  scale-craft.md
scripts/
  scale_plan.py
templates/
  scene.html
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Inspired by the publicly visible techniques of MetaBallStudios, Real Data Comparison. This is an independent, original skill: it is not affiliated with or endorsed by them, and it contains none of their assets. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
