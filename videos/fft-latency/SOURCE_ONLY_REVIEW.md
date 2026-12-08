# Full FFT pilot · source-only review copy

19 November 2026 · second video increment. Baseline:
`0a083c1274f3792f0385c526e01d3488285ccd22`, draft PR #4.
**Separate unadopted 80-second review, not the frozen v7 candidate.**
This puts the existing source-only ending into full lesson context so the
design decision can be reviewed. It does not adopt that release route,
replace the earlier movies or silently clear their live-lesson release gate.

## Exact copy and bounded changes

File: `fft-source-only-review.mp4` · 732,406 bytes · silent H.264 ·
1280×720 · 24 fps · 1,920 frames · 80.0 s.
SHA-256: `790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e`.
The private review file is supplied separately; no public destination or
access grant is embedded here. [Render evidence](source-only-review/render-report.json).
The [descriptive text alternative](DESCRIPTIVE_TRANSCRIPT.md) combines every
caption with visual descriptions for this exact silent copy; it remains a
draft requiring equivalence and assistive-technology review.
Use the [worksheet for this exact copy](SOURCE_PLAYBACK_REVIEW.md) for full
playback feedback and optional local hash/probe/decode verification. It does
not reuse the older movie's ending prompts or claim its native smoke test.

The first 70 seconds route through the same 34px caption-layout source as
the previous full review. Arithmetic, assumptions, bar timing and four claim
distinctions are unchanged. This is SOURCE-pixel reuse, not a claim that
separately encoded streams have byte-identical first 70 seconds.
Only the final 10 seconds use the [source-only proposal](SOURCE_ENDCARD.md).

| Window | Reading caption |
|---|---|
| 70–75 s | Inspect the synthetic notebook source, linked in the description. |
| 75–80 s | No live lesson or real-grid benchmark is claimed. |

The card explicitly says “Source code only · not a live interactive app.”
Its concept path remains Fourier methods → component costs → end-to-end
latency; faster computation is distinguished from validated grid readiness.
This is one response to a specific unresolved CTA defect, not a new topic
or another timing/copy alternative. The 19 cue windows stay unchanged.

![Decoded first source-only ending cue, with a word-preserving two-line caption](source-only-review/ending.png)

The first assembly exposed an orphan “description.” on line two. The final
assembly changes ONLY that caption's line break to:

> Inspect the synthetic notebook source,
> linked in the description.

Exact words and 70–75 s timing are retained. The archive's proposal code,
JSON, stills and ten-second excerpt are not edited. The small assembly
override is separated in [source-only-review.json](source-only-review.json).
Typography is 34px in the earlier captions and the existing 32px bold
ending caption; persistent ending labels go down to 28px. Density and small
secondary credits still need device/editorial review, not inferred approval.

## Matching unpublished description

Draft copy for THIS review identity only; not posted or approved:

> Halving a 20 ms Fourier step in a sequential 100 ms workload gives
> 10 + 80 = 90 ms overall—about 1.11× faster, not 2×. We assume unchanged
> other work, unchanged accuracy and no added overhead. These are synthetic
> numbers, not a benchmark or evidence of real-grid readiness.

- [Inspect the public Python/Marimo notebook source](https://github.com/jeunjetta/math-in-context-/blob/7905dc2b30ad9c05436f4db4a03d9cfe34224ffc/apps/fft_and_latency.py). Source code only; not a hosted interactive lesson. Local execution needs a suitable Python/Marimo environment.
- [FFTW authors' numerical-accuracy context](https://fftw.org/accuracy/comments.html), not evidence for a new FFT or these hypothetical timings.
- [Amdahl (1967), historical unchanged-work context](https://doi.org/10.1145/1465482.1465560). Our synthetic component-speedup formula is derived in the [source note](AMDAHL_SOURCE_NOTE.md); the paper is not evidence for these timings or grid readiness.
- Educational inspiration: [3Blue1Brown's Fourier lesson](https://www.3blue1brown.com/lessons/fourier-transforms/). All visuals here are original; no clips or distinctive assets reused.

Notebook source fetched fresh on 19 November at the immutable commit above;
Git blob identity matches `bf6eb0d52cb3bb20f0ec2747a0648612eb1af09a`.
PR #1 remains unmerged and main remains the template. No live URL verified.
The available public-fetch route rejected the deployments endpoint as
unsupported; this does not establish account/deployment state. No account
settings inspected/changed, guessed Pages address or Open Notebook deployment.

## Reproduction and actual validation

Content stays in the existing lesson/end-card JSON, with a small wrapping
override; [resolved lesson](source-only-review/resolved-lesson.json) and
[matching full-length VTT](source-only-review/fft-source-only-review.vtt)
identify this assembly without modifying the canonical frozen files.
From `videos/`, use a NEW output directory:

```sh
uv run --locked python -m unittest test_source_only_review -v
uv run --locked python source_only_review.py --out out/source-only-new
```

Full decode and all 1,920 timestamps pass. The 39 cut/midpoint samples and
seven contact sheets are reproducible under ignored `out/`. Inspected decoded
frames 840, 1679, 1680, 1799, 1800 and 1919 at full size and final contact
sheet 07 at reduced size: equation legible, old caption ends before the 70 s
cut, both ending cues switch correctly, no clipping seen in these samples,
orphan removed. This is not full human/normal-speed/device playback or audio
synchronization; no audio exists. No native/browser restriction was retried.

Five focused tests pass in 0.358 s: old cue/assumption preservation, scoped
frame routing, selected component-pixel identity, caption-only changed pixels
and word sequence, invalid inputs and no-overwrite. Final suite:
**144 pass in 166.463 s**. Review HTML, caption-pacing/narration copy and
whitespace checks pass. Hashes bind source, resolved content, VTT, fonts and
movie. The superseded first assembly stays ignored and was not distributed.

Existing Python/Pillow 12.3.0 and lockfile retained. Official
[Pillow licence](https://pillow.readthedocs.io/en/stable/about.html),
[FFmpeg commands](https://ffmpeg.org/ffmpeg.html) and
[FFmpeg legal notes](https://ffmpeg.org/legal.html) checked 19 November.
External DejaVu and GPL-enabled libx264 encoder are not bundled. No new
dependency, paid service, fabricated voice or blanket commercial/codec clearance.

Next: review THIS full copy on the intended device, especially the 70 s cut,
reading load and 49–61 s cards. Decide whether to adopt the source-only route;
only then reconcile canonical candidate/captions/publication package together.
Until then frozen v7, previous larger-caption review and original release gates
stay intact. Human math/editorial/rights, accessible full playback, audio choice
and retiming if needed, parent reconciliation, authorized review route and exact-
version publication approval remain open. Nothing uploaded to YouTube, posted,
merged, deployed or newly automated. No research conclusions changed.

## 9 December 2026 · bounded arithmetic and source-text review

Assistant review against live PR #4 source commit
`07ca30a378f92b8c9c7ea8a280359528b7607a25`. This is not independent human
mathematical/editorial approval. Scope: all eight resolved scenes, 19 reading
cues, assumptions and matching unpublished description above. The pinned
manifest, its rendering-source hashes, resolved lesson and VTT hashes pass
`descriptive_transcript.load()` checks. Reference movie SHA-256 remains
`790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e`;
the movie itself was not accessed, decoded or re-rendered in this review.

| Window | Reproduced check | Scope and limitation |
|---|---|---|
| 8–18 s | 20 + 80 = 100 ms. Fourier share is 20/100 = 1/5. | Invented elapsed times for one sequential workload, not instruction shares or telemetry. |
| 18–30 s | 20/2 = 10 ms; 10 + 80 = 90 ms; 100 − 90 = 10 ms saved. | Other work unchanged, same accuracy and no added overhead are assumptions. Accuracy preservation is not proved by faster arithmetic. |
| 30–40 s | Old/new = 100/90 = 10/9 ≈ 1.11×. | “About” correctly marks rounding. The 10% latency reduction is not a 2× whole-workload gain. |
| 40–49 s | Zero Fourier time leaves 80 ms; 100/80 = 5/4 = 1.25×. | Ideal model ceiling, not an achieved benchmark; any positive Fourier time stays below it. |
| 49–61 s | Complexity: operation-count growth. Stability: numerical-error behavior. Latency: elapsed whole-workload time. Readiness: separate system/deadline validation. | These are distinct questions. The arithmetic supplies neither an error analysis nor a deadline bound; card readability is not approved here. |
| 61–70 s | Accuracy, data movement and worst-case deadlines are explicitly further checks. | No operational recommendation, new FFT, real-time EMT or grid capability follows. |
| 70–80 s | CTA offers the immutable Python/Marimo source, not a deployed lesson. | PR #1 is still unmerged; no running app or Open Notebook deployment was verified. |

The concept connection is Fourier methods → component cost → whole-workload
latency. Grid readiness is a separate validation question, not the next
automatic implication. The source notebook at
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc` uses the same sequential formula
and assumptions; no notebook or research conclusions were changed.

Primary-source context rechecked 9 December:
[Amdahl's original 1967 paper, CMU scan](https://www.cs.cmu.edu/~18742/papers/Amdahl1967.pdf)
discusses sequential overhead and problem irregularities; it is historical
context, not the origin of our synthetic times or a grid-readiness result.
[FFTW's introduction](https://www.fftw.org/fftw3_doc/Introduction.html)
distinguishes planning from execution, including one-time planning costs;
[the authors' accuracy comments](https://fftw.org/accuracy/comments.html)
discuss implementation-dependent floating-point errors. These support keeping
the questions separate, not an assertion that a faster implementation keeps
accuracy or avoids overhead. No source figure, clip or quotation was reused;
read access is not asset/codec/commercial-use clearance. See the existing
[Amdahl source note](AMDAHL_SOURCE_NOTE.md) for the additive derivation.

Validation: `uv sync --locked`; exact `Fraction` calculation from the pinned
lesson independently reproduces 90 ms, 10 ms saved, 1/10 latency reduction,
10/9 gain and 5/4 ceiling. `uv run --locked python -m unittest
test_amdahl_accounting test_source_companion test_source_only_review
test_package -v`: 20 focused tests pass in 0.347 s. These include selected
component-pixel tests, not encoded-film inspection. No arithmetic or
source-text contradiction found in this inspected scope; no full-suite,
clipping, playback, accessibility or audio-synchronization claim.

Next remains human review of this exact full copy and its companion text/image,
especially reading density and the 70 s transition. Intended-device/accessibility
and human math/editorial/rights review, audio/route choice, parent/package
reconciliation, authorized public destination and explicit exact-version
publication approval remain open. This check clears none of those gates.
