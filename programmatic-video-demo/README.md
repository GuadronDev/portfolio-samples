# Programmatic Video Engine — motion study

## V2 — HyperFrames / Guadrón Studios

[**View the improved Full HD vertical video, composition and QA**](hyperframes-v2/). The V2 edition uses HyperFrames, GSAP and the Guadrón Studios brand palette. The original independent Python renderer is documented below.

---

An independent, data-driven vertical motion graphics sample with fictional real-estate campaign copy. It converts a JSON scene manifest into an H.264 MP4 with animated wireframes, typography, transitions and a timeline indicator.

## Run

Requires Python 3.10+, Pillow 10.1+ and FFmpeg with libx264 on PATH.

```sh
python -m pip install 'Pillow>=10.1'
python -m unittest -v
python render.py --scenes scenes.json --output demo.mp4
```

The provided manifest produces a silent 9-second video at 540×960, 24 fps. Eight unit tests cover timeline boundaries, easing, invalid duration, image format and frame variation.

## Scope

This is a standalone illustrative renderer, not Remotion or Hyperframes, and not a production video service. It uses Python, Pillow and FFmpeg rather than an npm-based pipeline. Scene text is deliberately short; production typography, accessibility, audio, image ingestion, localization and media validation are outside scope. All copy and geometry are synthetic; no client assets or proprietary code are included.
