# A lower average does not make the first run faster

13 December 2026. **Optional unpublished after-video exercise, not a new cut
or an approved release.** The [editable data](setup-cost-check.json) refers to
the existing unadopted 80-second source-only review, source snapshot
`91d5524c16b1cb3b4f8e38bb48eb9d372f78cb06`. No movie bytes were read here.
The first milestone and its script/captions remain unchanged.

## Predict

Keep the pilot's synthetic 100 ms baseline: 20 ms Fourier work plus 80 ms
other work. Halving Fourier time gives **90 ms per workload before setup**.
Now suppose the improved path needs **8 ms of setup once before the first
workload, inside the batch timing region**. Reuse it for four workloads.

Is the mean time per workload 90, 92 or 98 ms? Does each workload take that mean?

Assume sequential work, unchanged accuracy/other work, deterministic toy times,
no additional costs and compatible reuse without rebuilding the setup. The
8 ms is new cost on the improved path, not already counted in the original
80 ms. These assumptions are not measured properties of FFTW or any grid.

## Answer

**92 ms mean; the first workload still takes 98 ms.**

The durations, charging setup to the first workload, are **98, 90, 90, 90 ms**.
Their sum is **368 ms**; dividing by four gives 92 ms. Choosing 90 omits
setup from the timed batch. Choosing 98 charges setup on every workload.
None of the four individual durations is 92 ms.

| Workloads | First (ms) | Each later workload (ms) | Batch total (ms) | Mean (ms) |
|---:|---:|---:|---:|---:|
| 1 | 98 | 90 | 98 | 98 |
| 4 | 98 | 90 | 368 | 92 |
| 8 | 98 | 90 | 728 | 91 |

The “later” entry is the reuse cost if another workload occurs, not a second
workload inside the one-workload row. For setup cost $P\ge0$, reuse cost
$L>0$ and integer $m\ge1$, direct sequential accounting gives

$$
T_{\mathrm{batch}}=P+mL,\quad
\overline T=L+P/m,\quad T_{\mathrm{first}}=P+L.
$$

Here $P=8$ and $L=90$ milliseconds. As $m$ increases the mean approaches
90 ms, but the first-workload duration remains 98 ms. This average is not
a worst-case latency measurement or evidence of real-time grid readiness.

Unlike the [per-workload overhead exercise](OVERHEAD_CHECK.md), this model
charges the extra cost **once**, not on every run. Both produce 98 ms for a
single workload; for four, recurring 8 ms gives 392 ms, not 368 ms.
Do not switch between these cost models without changing the assumption.

## Source and concept connection

The [FFTW authors' manual introduction](https://www.fftw.org/fftw3_doc/Introduction.html),
checked 13 December 2026, distinguishes planning from plan execution and
explains the importance of one-time planning cost for a single transform.
It motivates asking what is inside a timing region; **it supplies none of
our invented millisecond values or speedups**. This exercise does not establish
when an actual plan can be reused; compatible configuration is an assumption.

Compatible reuse **amortizes** setup cost per workload. A batch mean
**does not determine** first-workload latency. Arithmetic-complexity analysis
and numerical-error analysis remain separate from either elapsed-time number.
This is one optional follow-up idea; do not add it to the already dense
49–61 s four-question scene without a separate editorial decision.

## Reproduction and limits

From `videos/`: `uv run --locked python -m unittest test_setup_cost_check
test_overhead_check test_amdahl_accounting test_package -v`.
Exact-rational checks compare the table with the unchanged pilot model and
an explicit list of sequential durations. They test arithmetic/source identity,
not measured speed, human comprehension, planning behavior or playback.

Original text/table only; no copied figure, clip, quotation or benchmark.
FFTW is not installed, linked or redistributed. Its
[license page](https://www.fftw.org/fftw3_doc/License-and-Copyright.html)
describes GPL terms and alternative commercial licensing; citing documentation
is not selecting that software or claiming blanket commercial-use clearance.
No new renderer, dependency, service, audio or purchase. Human editorial/math/
rights review and all existing exact-version release approvals remain open.
