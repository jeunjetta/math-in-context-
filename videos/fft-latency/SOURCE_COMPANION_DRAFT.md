# Source-only FFT companion · DRAFT FOR KARIN'S REVIEW

6 December 2026. **NOT APPROVED FOR PUBLICATION.** This is an unadopted
writing option for the current source-only review, not the historical v7
[companion](SUBSTACK_DRAFT.md). No post has been created or published.
Source baseline: `33f92adeb9f50327ae09b83425e366e4e71167ed`.
Reference: `fft-source-only-review.mp4`, 80 seconds, silent; SHA-256
`790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e`.
This reference does not supply the movie or establish a local hash check.

<!-- BEGIN ARTICLE -->
# Twice as fast—but only ten milliseconds saved?

Suppose the Fourier step in a program becomes twice as fast. Does the whole
job become twice as fast? Predict before reading on.

An FFT computes a discrete Fourier transform efficiently, but it is one
component of a workload. Here is a synthetic example—not a benchmark,
sampling interval or operational deadline. Assume sequential work,
unchanged accuracy, unchanged other work and no added overhead.

<!-- BEGIN MODEL CHECKED EXAMPLE -->
| Work | Before | After |
|---|---:|---:|
| Fourier computation | 20 ms | 10 ms |
| Other work | 80 ms | 80 ms |
| End-to-end total | 100 ms | 90 ms |

Halving Fourier time saves **10 ms**. Overall speedup is
**100 / 90 ≈ 1.11×**, not **2×**.

Even zero Fourier time leaves **80 ms** of other work: the ideal ceiling
is **100 / 80 = 1.25×** in this model.
<!-- END MODEL CHECKED EXAMPLE -->

![Two bars use the same time scale. Before: 20 ms Fourier computation plus 80 ms other work equals 100 ms. After: 10 ms Fourier computation plus the same 80 ms equals 90 ms. Halving Fourier time saves 10 ms, or 10% of the original elapsed time. Overall speedup is 100 / 90 ≈ 1.11×, not 2×. Synthetic sequential work assumes the same accuracy, unchanged other work and no added overhead; it establishes no grid readiness.](companion-figure/figure-1280.png)

The unchanged work sets the ceiling. For an improved step's fraction `f`
of baseline elapsed time and step speedup `k`, total speedup is
`1 / ((1-f) + f/k)`. Here `f = 0.20` and `k = 2`; `k` is not a measured
processor-count scaling law. Overlapping stages need a different timing model.

Four questions remain separate:

- **Arithmetic complexity:** how do operation counts grow?
- **Numerical stability:** how do computation errors behave?
- **End-to-end latency:** how long does the whole job take?
- **Real-time readiness:** has the complete system been validated against its deadlines and requirements?

This arithmetic establishes no new FFT, numerical-accuracy guarantee or
real-time grid capability. In the concept graph, Fourier methods lead to
algorithms, then component costs and whole-workload latency; readiness needs
separate validation. Those links are not mathematical equivalences.

Watch the 80-second companion video:
**[ADD_APPROVED_VIDEO_URL_BEFORE_PUBLICATION]**.

Then [inspect the synthetic Python/Marimo source code](https://github.com/jeunjetta/math-in-context-/blob/7905dc2b30ad9c05436f4db4a03d9cfe34224ffc/apps/fft_and_latency.py).
That link is source code, **not a live interactive lesson**. Local execution
requires a suitable Python/Marimo environment; reading this article needs none.

Without replay, explain why the other 80 ms stayed fixed and name one thing
the calculation does not establish.

### Sources and further exploration

- [Amdahl (1967)](https://doi.org/10.1145/1465482.1465560): historical unchanged-work context, not evidence for the synthetic timings. The formula here follows from our additive-time assumptions.
- [FFTW authors' accuracy notes](https://fftw.org/accuracy/comments.html): implementation/accuracy context, not a timing claim.
- [3Blue1Brown's Fourier explanation](https://www.3blue1brown.com/lessons/fourier-transforms/): credited educational inspiration; no footage, voice or distinctive assets reused.
<!-- END ARTICLE -->

## Editorial handoff — not reader-facing copy

This is original project copy adapted from the existing companion and current
source-only description, with a source-code CTA rather than a hosted-lesson
promise. It does NOT adopt that route or remove a gate from v7. Preserve both
drafts until the release design is chosen. The marked article is not a
transcript, soundtrack, new lesson or claim about the research agent's work.

The numerical block is compared with the pinned resolved source-only lesson
and `lesson_model.metrics` by `test_source_companion.py`. Those checks cover
literal content/identity drift, not mathematical/editorial approval, reader
understanding or actual display in Substack. No render, decoded-frame,
clipping, equation-display, audio-sync or intended-device review was performed
for unchanged media. On 7 December an original optional illustration and
model-derived alt text were added; see [provenance, reproduction and image
inspection limits](COMPANION_FIGURE.md). They remain unadopted and need their
own human/device/rights review. No creator screenshot or paper figure is supplied.

Source links checked 6 December 2026: immutable notebook source via current
PR #1, original Amdahl scan/context via [AMDAHL_SOURCE_NOTE.md](AMDAHL_SOURCE_NOTE.md),
FFTW authors and the creator's Fourier lesson. These sources do not validate
the invented timings or imply commercial rights to reuse their assets.
No new renderer/tool/font/asset selected, paid service or blanket rights
clearance. Open Notebook is source-management context, not a claimed deployment.

Before any release:

- [ ] Choose the source-only route and approve this exact article revision.
- [ ] Obtain the video's separate math/editorial/rights, accessibility/device and exact-version publication approvals.
- [ ] Replace the video placeholder with the approved published destination; no video URL is presently supplied.
- [ ] Preview tables, symbols, links and any approved image/alt text on the intended device and publishing surface.
- [ ] Reconcile parent PRs and the exact candidate/caption/package identities.
- [ ] Obtain explicit permission to publish the post; draft approval alone is not publication permission.

The source-code link is usable as a code reference, not a promise of an
installed or tablet-usable lesson. No iframe, equation widget, live app or
guessed Pages URL is required by this draft. A later interactive lesson needs
its own verified address and usability checks. Do not publish editorial
notes, review hashes or unresolved placeholders as reader copy.

From `videos/`: `uv run --locked python -m unittest test_source_companion
test_package -v`. This file has no generator or new runtime dependency.
