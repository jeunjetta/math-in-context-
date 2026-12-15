# Source-only FFT pilot · frame-exact edit map

6 December 2026. **Source timeline only; unadopted and not approved for publication.**

Reference: `fft-source-only-review.mp4` · 24 fps · 1920 frames. SHA-256: `790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e`.
Source baseline: `862acc7babd48cf695c19a63d2f8111098185f7e`. The matching [JSON map](source-edit-map.json) is derived from pinned resolved lesson/caption/render evidence.

Every range is **start inclusive, end exclusive**. Frames are zero-based: the last included frame is 1919; 1920 is the endpoint, not an extra frame. At this constant 24 fps, divide a frame index by 24 for seconds. This is a production reference, not a certified EDL/NLE import format.

No movie was opened or decoded here. The hash is a reference from repository evidence, not a fresh check of a local movie. This map is not new encoded-boundary, playback, visual/clipping/equation-legibility or speech-sync evidence. The film remains silent; future speech needs its own actual alignment.

## Scene ranges

| Scene | Heading | Start frame | End frame (exclusive) |
|---|---|---:|---:|
| hook | A faster FFT. A faster system? | 0 | 192 |
| baseline | First, measure the whole journey. | 192 | 432 |
| halve | Only the Fourier block shrinks. | 432 | 720 |
| formula | Kernel speed is not system speed. | 720 | 960 |
| ceiling | Even an instant FFT has a ceiling. | 960 | 1176 |
| distinctions | Four questions. Four different tests. | 1176 | 1464 |
| readiness | Faster is useful. Readiness is more. | 1464 | 1680 |
| end | Measure the whole job. | 1680 | 1920 |

## Caption and active-panel ranges

| Cue | Scene | Frames [start, end) | Caption | Active panel |
|---:|---|---|---|---|
| 1 | hook | [0, 96) | Suppose Fourier computation becomes 2× as fast. | — |
| 2 | hook | [96, 192) | Does the whole system become 2× as fast? Pause and predict. | — |
| 3 | baseline | [192, 312) | Imagine sequential work taking 100 milliseconds. | — |
| 4 | baseline | [312, 432) | Fourier work takes 20 ms. Everything else takes 80 ms. | — |
| 5 | halve | [432, 528) | Divide Fourier time by 2: 20 ms becomes 10 ms. | — |
| 6 | halve | [528, 624) | The other 80 milliseconds stays unchanged. | — |
| 7 | halve | [624, 720) | 10 + 80 = 90 ms. We saved 10 milliseconds. | — |
| 8 | formula | [720, 840) | Overall speedup is old time divided by new time. | — |
| 9 | formula | [840, 960) | 100 divided by 90 is about 1.11×, not 2×. | — |
| 10 | ceiling | [960, 1068) | Even zero Fourier time leaves 80 milliseconds. | — |
| 11 | ceiling | [1068, 1176) | In this model, the speedup limit is about 1.25×. | — |
| 12 | distinctions | [1176, 1248) | Arithmetic complexity asks how operation counts grow. | Complexity |
| 13 | distinctions | [1248, 1320) | Numerical stability asks how computation errors behave. | Stability |
| 14 | distinctions | [1320, 1392) | Latency measures elapsed time for the whole workload. | Latency |
| 15 | distinctions | [1392, 1464) | Readiness needs validation against system deadlines. | Readiness |
| 16 | readiness | [1464, 1572) | Check accuracy, data movement, and worst-case deadlines. | — |
| 17 | readiness | [1572, 1680) | This toy arithmetic proves no new FFT or real-time grid capability. | — |
| 18 | end | [1680, 1800) | Inspect the synthetic notebook source, linked in the description. | — |
| 19 | end | [1800, 1920) | No live lesson or real-grid benchmark is claimed. | — |

## Source motion/equation landmarks

These markers describe the existing source logic, not measured subpixel motion completion. The ceiling equation begins with its second caption cue; the bar settles earlier.

| Scene | Event | Frame |
|---|---|---:|
| halve | bar transition ends | 504 |
| ceiling | bar transition ends | 1032 |
| ceiling | ceiling equation appears | 1068 |

The source-only ending occupies [1680, 1920); its disclosure starts at 1800. It offers notebook source, not a deployed lesson. The older [storyboard](storyboard.md) remains historical v7 context. Use the [exact-copy playback worksheet](SOURCE_PLAYBACK_REVIEW.md) for human review; the map cannot complete that review or grant movie access.

## Reproduction and limits

From `videos/`: `uv run --locked python source_edit_map.py --check`; `uv run --locked python -m unittest test_source_edit_map test_descriptive_transcript -v`. After a deliberate source change, use `--write` to regenerate only this map and its JSON. Rational frame-grid checks reject unrepresentable boundaries rather than round them. Existing pinned loader checks the manifest, resolved lesson, VTT and twelve render sources; no movie input or rendering dependency is used by the map generator.

Standard-library [Fraction documentation](https://docs.python.org/3.12/library/fractions.html) and [Python license](https://docs.python.org/3.12/license.html) checked 6 December 2026. No new renderer, dependency, font, asset or rights clearance. Human math/editorial/rights, intended-device/accessibility review, audio/route choice, parent reconciliation and explicit exact-version publication approval remain open.
