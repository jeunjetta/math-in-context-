# Source-only FFT pilot · optional human recording sheet

4 December 2026. **UNRECORDED OPTION — not a soundtrack decision, aligned captions or publication approval.**

Reference movie: `fft-source-only-review.mp4` · 80 seconds · silent. SHA-256: `790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e`.
Source baseline: `72cf87f82dcb3a7879d62ec335ec7d3eb89df621`. No movie bytes are needed to generate this text sheet; its identity comes from the pinned repository manifest, not a fresh local movie check.

Use this only if authorized human narration is chosen for the source-only route. The older [recording brief](NARRATION_BRIEF.md) and [script](NARRATION_SCRIPT.md) target frozen v7 and a destination-neutral ending; do not substitute them for this sheet. Neither option is adopted. No specific narrator or voice rights are supplied.

## Original spoken copy against the current silent reading track

Windows and trailing pauses are rehearsal allocations, NOT observed speech times. The speech is deliberately not verbatim caption text. Do not lay it over the movie and label the existing VTT/SRT speech-aligned. Column association is for editorial comparison only.

| Target seconds | Current reading caption (not speech) | Proposed human speech | Trailing pause | Words / mechanical wpm |
|---|---|---|---|---|
| 0–4 | Suppose Fourier computation becomes 2× as fast. | Suppose Fourier computation runs twice as fast. | 0 s | 7 / 105.00 |
| 4–8 | Does the whole system become 2× as fast? Pause and predict. | Does the whole job? Make your prediction. | 1 s | 7 / 140.00 |
| 8–13 | Imagine sequential work taking 100 milliseconds. | Imagine sequential work taking one hundred milliseconds. | 0 s | 7 / 84.00 |
| 13–18 | Fourier work takes 20 ms. Everything else takes 80 ms. | Twenty milliseconds for Fourier computation; eighty for everything else. | 0 s | 9 / 108.00 |
| 18–22 | Divide Fourier time by 2: 20 ms becomes 10 ms. | Halve Fourier time: twenty milliseconds becomes ten. | 0 s | 7 / 105.00 |
| 22–26 | The other 80 milliseconds stays unchanged. | Eighty stays fixed; assume unchanged accuracy, no added overhead. | 0 s | 9 / 135.00 |
| 26–30 | 10 + 80 = 90 ms. We saved 10 milliseconds. | Ten plus eighty: ninety milliseconds. Ten milliseconds saved. | 0 s | 8 / 120.00 |
| 30–35 | Overall speedup is old time divided by new time. | Overall speedup divides old elapsed time by new elapsed time. | 0 s | 10 / 120.00 |
| 35–40 | 100 divided by 90 is about 1.11×, not 2×. | One hundred over ninety: about one point one one, not two. | 0 s | 11 / 132.00 |
| 40–44.5 | Even zero Fourier time leaves 80 milliseconds. | Even instantaneous Fourier work leaves eighty milliseconds elsewhere. | 0 s | 8 / 106.67 |
| 44.5–49 | In this model, the speedup limit is about 1.25×. | The model's limiting speedup is one point two five. | 0 s | 9 / 120.00 |
| 49–52 | Arithmetic complexity asks how operation counts grow. | Arithmetic complexity: how operation counts grow. | 0 s | 6 / 120.00 |
| 52–55 | Numerical stability asks how computation errors behave. | Numerical stability: how computation errors behave. | 0 s | 6 / 120.00 |
| 55–58 | Latency measures elapsed time for the whole workload. | Latency: elapsed time for the whole job. | 0 s | 7 / 140.00 |
| 58–61 | Readiness needs validation against system deadlines. | Readiness: validated behavior within system deadlines. | 0 s | 6 / 120.00 |
| 61–65.5 | Check accuracy, data movement, and worst-case deadlines. | Check accuracy, data movement, and worst case deadlines. | 0 s | 8 / 106.67 |
| 65.5–70 | This toy arithmetic proves no new FFT or real-time grid capability. | Synthetic arithmetic proves no new FFT or real-time grid readiness. | 0 s | 11 / 146.67 |
| 70–75 | Inspect the synthetic notebook source, linked in the description. | Inspect the synthetic notebook source linked in the description. | 0 s | 9 / 108.00 |
| 75–80 | No live lesson or real-grid benchmark is claimed. | No live lesson or real-grid benchmark is claimed. | 1 s | 9 / 135.00 |

Total: 154 words, 2 s planned pauses; 115.50 mechanical words/minute across 80 s. Maximum cue: 146.67 wpm.
Tokenizer keeps internal apostrophes and splits hyphenated words. The 160-wpm ceiling is only a draft planning budget, not measured duration, intelligibility, accessibility or comprehension.

Editor input rule (5 December 2026): speech must use spelled-out English with ASCII letters, spaces and basic punctuation (apostrophe, hyphen, comma, period, semicolon, colon, question/exclamation mark). Digits, equations, numeric shorthand and unsupported characters fail before counting instead of being silently skipped. This rule applies only to proposed speech, not the unchanged reading captions or time fields. It is not automatic pronunciation, acronym-duration estimation or mathematical/editorial validation. To support other languages or notation, deliberately extend the tokenizer and tests rather than strip characters.

## Directing and editorial checkpoints

- Speak naturally to one technically curious person. No creator imitation, synthetic placeholder voice, music, paid recording service or voice cloning.
- Preserve the prediction pause. Say milliseconds and the decimal factors aloud; emphasize that only one step changes. Do not time-stretch a read to fit.
- At 22–26 s, speech adds the accuracy/overhead assumptions while the reading caption only describes fixed other work. This is extra concurrent information: listen and inspect before choosing to keep it or retime the whole candidate.
- At 49–61 s, make four distinct vocal resets. Complexity counts operations; stability concerns computation errors; latency covers the whole job; readiness requires separate deadline validation.
- At 70–80 s, explicitly offer source code, not a running interactive lesson. Keep the no-live-lesson/no-real-grid-benchmark disclosure. This ending does not deploy anything or adopt the release route.

Assumptions remain sequential work, unchanged other work, unchanged accuracy and no added overhead. Synthetic accounting: 20 + 80 = 100 ms; 10 + 80 = 90 ms; 100/90 ≈ 1.11×; zero Fourier time leaves an ideal 1.25× ceiling. Concept path: Fourier methods → algorithm/component cost → whole-workload latency. System readiness is a separately validated application question.

## Recording handoff — only after an audio decision

Obtain an authorized, consented human read with an existing recording method. Log actual words, breaths and cue boundaries; listen for intelligibility. Then transcribe the actual take, align new captions and retime visuals if necessary as one separate candidate with a new identity. Inspect complete playback and numeric/category transitions, including 21 s, 43 s and 44.5 s. No audio exists here: speech/caption synchronization is not applicable, not passed. No new render, frame or clipping inspection was performed for unchanged pixels.

Human math/editorial/rights, intended-device and accessible playback, source-only adoption, parent-PR reconciliation and explicit exact-version publication approval remain open. The silent route remains an option.

## Sources, provenance and reproduction

Original Math in Context text, adapted from the project rehearsal script and pinned source-only captions; no podcast/creator quotations, clips or distinctive assets. [FFTW authors’ accuracy notes](https://fftw.org/accuracy/comments.html) inform the error/runtime distinction, not the synthetic timings. [Python JSON docs](https://docs.python.org/3/library/json.html) and [license](https://docs.python.org/3/license.html) checked 4 December 2026. Standard-library text generation only; existing renderer, dependency lock and external tool/font licensing caveats remain unchanged. No blanket commercial rights clearance.

From `videos/`: `uv run --locked python source_narration.py --check`; `uv run --locked python -m unittest test_source_narration test_descriptive_transcript -v`. After deliberately editing `source-narration.json`, regenerate only this sheet with `uv run --locked python source_narration.py --write`. Pins are checked by the existing descriptive-transcript loader. Checks do not record audio, validate actual timing, render media, or approve release.
