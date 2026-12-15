# Guadrón Studios Motion V2 — HyperFrames

Independent portfolio motion study using the Guadrón Studios V2 palette and original, fictional architecture graphics. This version uses HyperFrames 0.10.45, HTML, CSS and GSAP. The previous Python/FFmpeg example remains intact.

[Watch/download MP4](guadron-studios-motion-v2.mp4)

![Three rendered scene frames](contact-sheet.png)

## Reproduce

Use Node.js 22.19+ (tested with isolated Node 22.22.0), FFmpeg, a supported Chromium browser, and network access for HyperFrames/GSAP and supported fonts. From this directory:

```sh
npx hyperframes@0.10.45 lint
npx hyperframes@0.10.45 check
npx hyperframes@0.10.45 render --output guadron-studios-motion-v2.mp4 --fps 24 --quality high --workers 1 --strict
```

## Verified output

9 seconds, 1080 × 1920, 24 fps, 216 frames, H.264 MP4, no narration or music. No console errors, 54 text elements passed WCAG AA, and three sampled hero frames had no layout issues. Four non-blocking lint warnings remain for timeline density and nested scene structure; no lint errors. The composition is a fixed three-scene design illustrating the workflow, not a dynamic JSON ingestion service or a production renderer. No client assets, personal data, or private source code are included.
