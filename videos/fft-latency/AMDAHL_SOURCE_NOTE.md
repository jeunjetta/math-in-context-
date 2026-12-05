# Why the pilot says “Amdahl-style accounting”

5 December 2026. Editorial/source supplement to the existing **unadopted,
unapproved 80-second source-only review**, not a new cut or a release decision.
Source baseline: `82dd51bf3523a4a76a18b87f2ec8dba4ebfddf9b`.
Movie reference SHA-256:
`790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e`.
The movie, captions, source/end cards and speech drafts are unchanged.

## Primary source and what it supports

Gene M. Amdahl, *Validity of the single processor approach to achieving large
scale computing capabilities*, AFIPS Spring Joint Computer Conference,
1967, pp. 483–485. [Canonical DOI](https://doi.org/10.1145/1465482.1465560)
and [original-paper scan hosted by CMU](https://www.cs.cmu.edu/~18742/papers/Amdahl1967.pdf).

The original paper discusses how sequential overhead, data management and
problem irregularities constrain benefits from parallel hardware. It supplies
historical context for the unchanged-work bottleneck, **not evidence for our
invented timings, a new FFT, modern hardware performance or grid readiness**.

The pilot is a component-acceleration example, not a processor-count study.
The formula below is derived here from its stated timing assumptions; it is
not a quotation or a claim that this notation appears in the 1967 paper.
The paper's historical instruction-count fractions are not interchangeable
with the pilot's fraction of baseline **elapsed time**.

## Original derivation for this lesson

Keep the same fixed workload and accuracy. Assume sequential additive times,
unchanged other work, and no new overhead. Let baseline total be \(T>0\),
let \(f\) be the fraction of that baseline elapsed time spent in the step
being improved, and let \(k\ge1\) be that step's speedup factor.

\[
T_{\rm step}=fT,\qquad T_{\rm other}=(1-f)T,
\]
\[
T_{\rm new}=(1-f)T+\frac{fT}{k},\qquad
G=\frac{T}{T_{\rm new}}=\frac{1}{(1-f)+f/k}.
\]

Here \(0\le f\le1\); the existing video renderer intentionally supports only
\(0<f<1\) and \(k>1\). The wider algebraic domain does not expand its API.

| Quantity | Pilot value | Meaning |
|---|---|---|
| \(T\) | 100 ms | Total baseline elapsed time |
| \(f\) | 20/100 = 0.20 | Improved step's baseline time share, **not** the unchanged share |
| \(k\) | 2 | Fourier-step speedup, **not** the number of processors |
| \(T_{\rm new}\) | 80 + 20/2 = 90 ms | Whole-workload time after the assumed change |
| \(G\) | 100/90 = 10/9 ≈ 1.11 | Overall speedup factor, not 2 |
| \(\lim_{k\to\infty}G\) | 100/80 = 5/4 = 1.25 | Ideal ceiling with unchanged other work |

For \(f<1\), the unchanged term gives the ideal ceiling \(1/(1-f)\).
The boundary cases clarify the denominator: \(f=0\) gives \(G=1\);
\(f=1\) gives \(G=k\) for finite \(k\), with no finite limiting ceiling;
\(k=1\) gives \(G=1\). These are properties of the additive model, not
predictions about overlapping, pipelined or changed-workload systems.

To compare with the common parallelism notation, the unchanged fraction
would be \(s=1-f\), giving \(G=1/[s+(1-s)/k]\). Only when a separate ideal
parallel model establishes \(k=p\) may that symbol stand for \(p\) processors.
No such processor scaling is assumed or measured in this video.

## Place in the concept graph

Fourier methods **use** an algorithm; profiling **assigns** its share of a
fixed workload's elapsed time; component acceleration **changes** that share's
cost; Amdahl-style accounting **bounds** whole-workload latency improvement.
Numerical stability asks a different error question, and real-time readiness
requires separate accuracy, data-movement and deadline validation.

This attribution belongs with the 30–40 s formula and 40–49 s ceiling in the
existing storyboard. It need not add another spoken definition or increase
the reading load of the four 49–61 s distinctions. The [matching unpublished
description](SOURCE_ONLY_REVIEW.md#matching-unpublished-description) now links
the historical source. This is a description/source-note update only; no
source card, caption, recording or rendered frame has been changed or adopted.

## Provenance, rights and checks

Checked 5 December 2026: read the original scan and the indexed ACM publisher
record for title, author, year, printed pages and DOI. Direct DOI/ACM page
opens failed in the retrieval route; the readable original scan was available.
The publisher record identifies ACM copyright and permission conditions:
free reading is **not** blanket commercial republication permission. Link
and cite only. No scan, figure, screenshot, passage or historical benchmark
data is copied into the film/repository, and no paid access was purchased.
The derivation, table and synthetic example above are original project text.
No renderer or tool is being selected; existing build/font/codec caveats remain.

From `videos/`, run `uv run --locked python -m unittest test_amdahl_accounting
test_package -v`. Exact-rational checks compare this parameter mapping with
the unchanged `lesson_model.metrics`, exercise 108 interior cases and check
unit rescaling. Finite tests supplement the displayed derivation; they do
not validate a historical performance claim, hardware, actual timing,
comprehension or the entire publishing package.

Next: human mathematical/editorial review of this attribution alongside the
existing exact-copy review. Audio/route choice, intended-device/accessibility
review, rights review, parent reconciliation and explicit exact-version
publication approval stay open. No new render or fresh frame/decode/audio-sync
review is claimed for unchanged media; no public posting, merge or deployment.
