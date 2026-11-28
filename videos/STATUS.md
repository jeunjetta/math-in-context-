# Video status log

## 29 November 2026 · integrate the recent transcript/exercise fixes

Source: live PR #4 head c3d14b9e23ce1b1a17ec8d791bd34f78d38b61a0;
freshly fetched exact commit/tree into isolated codex/video-* worktree.
Read main README, #1 README/AGENTS/ROADMAP/source registry/full FFT notebook,
video README/latest status and open #1–4. Main/video have no root
AGENTS/ROADMAP; #1–4 remain open/unmerged, #4 draft with no feedback.
Continue codex/video-teaser-pacing/PR #4; no new external PR stack.

Bounded increment: close the combined-regression evidence gap after the
recent transcript message and overhead-feedback/precision fixes. Previous
focused results are retained; this is the first new full-suite receipt for
their combined current tree, not a new candidate, feature or release approval.

Created a fresh local environment using uv sync --locked; Pillow 12.3.0
and uv.lock retained. CPython 3.12.14, uv 0.13.9; imports resolve to THIS
worktree and its environment. Install's hardlink warning fell back to a
successful copy. System runtime/FFmpeg/fonts and possible cache remain
shared: not a clean-host, cold-cache or cross-platform test.

Actual command from videos/:
uv run --locked python -m unittest discover -p 'test_*.py'
Result: 192 tests passed in 90.714s, OK, no skips reported.
This exercises the new feedback/precision cases alongside existing
render-source/frame-fit and synthetic media fixtures. Existing Pillow
getdata deprecation warnings remain non-fatal; no dependency upgrade.
CLI "choose a new output file" messages occur in expected overwrite-rejection
tests, not a failed suite or lost evidence.

Generated overhead, descriptive transcript, review HTML, rehearsal script,
source contrast and caption-pacing --check commands all pass.
Node 24.22.3 DOM-shim logic tests pass; these are not real-browser/native
media/keyboard/accessibility checks. Twenty-six local link occurrences
resolve across README, current playback worksheet, text/frame comparison
and overhead exercise; no external access, anchor or content validation
is implied. Whitespace and clean-before-log checks pass.

File changed: this status log ONLY. No production/test/scene/model/lesson/
caption/transcript/exercise text, dependency/lock, archived evidence, package,
notebook or research change. Test fixtures render/decode local synthetic
media; no new review-movie render, pixel/equation/clipping inspection,
candidate full-decode/hash recheck, normal-speed/device playback or speech-
sync evidence is claimed. The review film is unchanged and silent.

Official Pillow about/licensing context and FFmpeg legal page rechecked:
https://pillow.readthedocs.io/en/stable/about.html and
https://ffmpeg.org/legal.html. Current system FFmpeg is 7.1.5-0+deb13u1,
GPL-enabled with libx264; no binaries/fonts bundled. Existing build/font/
codec caveats remain, no new tool choice or blanket commercial clearance.
No paid service, voice, private/operator data, deployment/Open Notebook
assumption, publishing, merge, account/sharing change or new automation.

Next: full intended-device playback and human text-equivalence feedback,
then one observed issue/release-design recommendation. Gates remain human
math/editorial/rights, accessible playback, audio choice/retiming, source-only
adoption, parent reconciliation, authorized review route and exact-version
publication approval. No technical render blocker; a passing integrated
suite does not turn the rendered test into a finished reviewed video.

## 28 November 2026 · evening, refuse false printed exercise equalities

Source: live PR #4 head 268b08d50e32967ea866abc53ca51dfe108d22d8;
fetched exact head into an isolated codex/video-* worktree. Read live main
README, #1 README/AGENTS/ROADMAP/source registry/full FFT notebook,
video README/latest log and current overhead generator/data/tests.
Main/video lack root AGENTS/ROADMAP; #1–4 open/unmerged, #4 draft with
no feedback. Continue codex/video-teaser-pacing/PR #4, no new PR stack.

Observed precision gap in the OPTIONAL exercise: validating only overhead
and total allows separately rounded Fourier/other operands to form a false
printed equality. An in-memory synthetic stress fixture (100 ms baseline,
20.005 ms Fourier, 4001x component gain, 8 ms overhead) returned exact total
88, but printed "0.01 + 80 + 8 = 88 ms". This is a display bug in a reuse
case, NOT incorrect arithmetic or a defect in the current 100/20/2 movie.
No such fixture is saved as educational material or timing evidence.

Extracted shared display validation, called by both load() and document().
It applies existing lesson_model.context precision rules to every displayed
model operand, then the existing overhead/total and answer-choice guards.
Direct document reuse can no longer bypass these guards. Pure evaluate()
still returns exact fractions for otherwise valid inputs; it does not
inherit the two-decimal text restriction. Existing model/renderer untouched.

Two new tests failed before the fix and pass afterward: exact total with
unrepresentable operands; direct document overhead precision. They also
cover rejection before CLI writes in generate/check modes, no mutation,
and a valid cent-exact positive control. All 13 focused overhead/package
tests pass in 0.038s. Generated Markdown --check, byte-identical default
text assertion and whitespace pass. No full-suite/Marimo check/export,
render/decode, keyframe/equation/clipping, normal-speed/device or speech-sync
rerun. Previous test/visual results remain historical.

Files: overhead_check.py, test_overhead_check.py and this log only.
Exercise JSON/generated Markdown, movie/captions, descriptive text, package,
archived evidence, dependency/lock, notebook/research and mathematical
conclusions unchanged. Current official Python 3.12 Fraction documentation
checked: https://docs.python.org/3.12/library/fractions.html.
No tool migration, new licensing clearance, asset/voice, paid service,
private/operator data, deployment/Open Notebook assumption, publishing,
merge, account/sharing change or additional automation.

Next: intended-device complete playback/human text-equivalence feedback,
then one observed issue or release-design recommendation. Optional exercise
adoption remains separate. Gates remain human math/editorial/rights,
accessible playback, audio choice/retiming, source-only adoption, parent
reconciliation, authorized review route and exact-version publication
approval. No technical render blocker; tests do not complete human review.

## 28 November 2026 · model-derived overhead-exercise feedback

Source: live PR #4 head f4ca74835d9fb9d6ac908afc8af0849d49570510;
fetched exact commit into isolated codex/video-* worktree. Read live main
README, #1 README/AGENTS/ROADMAP/source registry/full FFT notebook and
video README/latest status/current worksheet/overhead data/helper/tests.
Main/video lack root AGENTS/ROADMAP; #1–4 remain open/unmerged, #4 draft
with no feedback. Continue codex/video-teaser-pacing/PR #4, no new PR stack.

Observed reuse bug: optional overhead exercise arithmetic already supports
other kernel gains, but its generated distractor feedback always said
"forgets to halve the Fourier step". That is false for a 4x or 2.5x model.
One sentence now derives "divide Fourier time by s" from the actual
kernel_gain. Default lesson still gives 98 ms with 8 ms overhead, and
10 ms break-even; regenerated text changes only that feedback sentence.
No new lesson, film variant or exercise adoption.

Added one parametrized regression for 4x and 2.5x in-memory fixtures,
including exact answer, saving, feedback and no-mutation assertions.
Both subcases failed on old wording before the fix; all eleven focused
overhead/package tests pass afterward in 0.037s. Default 2x wording,
generated-file --check and whitespace pass. Fixtures are not saved as
learner content. No full-suite, Marimo check/export, render/decode,
frame/clipping/equation, normal-speed/device or speech-sync rerun.
Previous visual evidence remains historical; current movie stays silent.

Files: overhead_check.py, test_overhead_check.py,
fft-latency/OVERHEAD_CHECK.md and this log only. No changes to exercise
JSON, exact arithmetic model, renderer, movie/captions, descriptive text,
archived evidence, package, dependencies/lock, notebook or research.
Current official Python Fraction docs and FFTW accuracy context checked:
https://docs.python.org/3/library/fractions.html and
https://fftw.org/accuracy/comments.html. These support arithmetic tooling
and scope separation, not synthetic timing evidence. No new tool choice,
license clearance, paid service, voice, private/operator data, deployment/
Open Notebook assumption, publishing, merge, account/sharing change or
additional automation.

Next: intended-device complete playback/human text-equivalence feedback,
then one observed issue or release-design recommendation. Optional exercise
adoption remains separate. Exact open gates remain human math/editorial/
rights, accessible playback, audio choice/retiming, source-only adoption,
parent reconciliation, authorized review route and exact-version publication
approval. No technical render blocker; code tests do not clear review gates.

## 27 November 2026 · evening, sampled descriptive-text visual comparison

Source: live PR #4 head d3206c2b0ac6ae97035704645b47c77917626e15.
Fetched live branch into an isolated codex/video-* worktree; exact base commit
and tree match. Read main and #1 README, #1 AGENTS/ROADMAP/source and concept
registries/full FFT notebook, current video README/log/text/helper and open
#1–4. Main/video have no root AGENTS/ROADMAP; #1–4 open/unmerged, #4 draft
without feedback. Continue codex/video-teaser-pacing/PR #4, no new PR stack.

Bounded increment: TRANSCRIPT_VISUAL_CHECK.md records an assistant comparison
of the existing descriptive text with 16 freshly decoded native 1280x720
frames across all eight scenes. Sampled moving/settled bars, quotient/ceiling,
all four focus panels, engineering warning and both ending caption states.
No substantive contradiction or clipping found in those samples; keep text
unchanged. This is not independent human equivalence review, unseen-frame
or continuous-motion verification, normal-speed comprehension, intended-device
legibility, assistive-tech testing or accessibility approval.

Existing exact-copy verifier rerun passed twelve source hashes, movie/VTT
identity, all 1,920 timestamps and complete decode: SAME 732,406-byte movie,
SHA256 790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e,
80s/24fps/H.264/no audio. Extraction succeeded with FFmpeg 7.1.5.
All 16 resulting PNGs actually viewed; local ignored QA only, not a new movie
or new distributed review copy. Report names frames/times/method/limits.

Files: new comparison report, README link, this log only. Locked environment
retains Pillow 12.3.0; 13 existing focused transcript/package tests pass in
0.054s. Transcript --check, linked-file checks and whitespace pass.
No full-suite rerun; previous full-suite results remain historical.
Movie, transcript JSON/Markdown, captions, renderer, archived evidence,
dependencies/lock, package, notebooks and research remain unchanged.

Official W3C transcript and FFmpeg select/legal docs checked, linked in report.
No new renderer/tool choice, bundled fonts/binaries, blanket commercial
clearance, paid service, voice, private/operator data, hosting/Open Notebook
deployment assumption, publishing, merge, PR metadata/account/sharing action
or additional automation. No technical render blocker.
Next: full intended-device playback and human text-equivalence feedback,
then one observed issue/release-design recommendation. Gates remain human
math/editorial/rights, accessible playback, audio choice/retiming, source-only
adoption, parent reconciliation, authorized review route and exact-version
publication approval. Silent-file speech sync is inapplicable, not passed.


## 27 November 2026 · distinguish transcript freshness from equivalence

Source: live PR #4 head e615567cb06a3562500b00bc3f1ce18b55a035d8;
isolated codex/video-* worktree with identical base tree. Read current main
inventory, #1 README/AGENTS/ROADMAP/registry/full FFT notebook, video README/
latest status, transcript JSON/generated text/helper and renderer. Main/video
have no root AGENTS/ROADMAP; #1–4 open/unmerged, #4 draft without feedback.
Continue codex/video-teaser-pacing/PR #4; no new external PR stack.

Concrete evidence-label correction: the transcript CLI previously said eight
descriptions and 19 cues 'match this draft'. Its checks pin source identity,
scene coverage, supplied text and generated-file freshness, not visual meaning.
Both generate/check success messages now explicitly state visual equivalence
and accessibility remain unverified; --check help names its narrow scope.
No visual mismatch or accessibility compliance failure is asserted by this
wording fix. Movie is untouched; descriptive JSON and generated Markdown
remain byte-identical. Archived evidence/results are not rewritten.

Files: descriptive_transcript.py, test_descriptive_transcript.py and this log.
Two new regressions cover generate/check wording with no real write, and an
in-memory deliberately false visual-description fixture that passes schema
validation. The fixture demonstrates the semantic limit; it is never saved
as an educational description. All 13 focused transcript/package tests pass
in 0.037s. Actual --check, --help and whitespace checks pass. No full-suite,
render/decode, keyframe/clipping/equation/device/full-playback or speech-sync
rerun; the film is still silent. Prior full-suite results remain historical.

Current official W3C WAI transcript and video-only-alternative guidance
rechecked: https://www.w3.org/WAI/media/av/transcripts/ and
https://www.w3.org/WAI/WCAG22/Understanding/audio-only-and-video-only-prerecorded.html.
No conformance determination, new renderer/tool choice, dependency/lock,
font/encoder, notebook/research, package or publication-identity change.
No paid service, voice, private/operator data, deployment/Open Notebook
assumption, publishing, merge, sharing/account action or new automation.
Next remains a human text-equivalence/intended-device pass and one observed
issue/release-design recommendation. Exact gates remain human math/editorial/
rights, accessible playback, audio choice/retiming, source-only adoption,
parent reconciliation, authorized review route and exact-version publication
approval. No technical render blocker; structural checks do not clear gates.

## 26 November 2026 · evening, reproduce the named review focus first

Source: live PR #4 head 626ab33e4a00b1008c7c6f9b72c4c322a4253ccd;
isolated codex/video-* worktree with identical base tree. Read live main/
#1–4, main and #1 README, #1 AGENTS/ROADMAP/registry/full FFT notebook,
video README/latest log, rebuild and verifier. Main/video still lack root
AGENTS/ROADMAP; #1–4 open/unmerged, #4 draft with no comments/reviews.
Continue existing codex/video-teaser-pacing/PR #4, no new external stack.

Bounded handoff correction: README's first reproduction command block now
builds/verifies the SAME source-only review focus and runs the full workshop
suite. Frozen v7/alternate commands remain, explicitly reference-only.
Previously the main block rendered v7 while focus reproduction required a
separate link; it was labelled, not known to have caused a wrong review.
This is command-path clarity, not source-only adoption or a new video cut.

Executed the documented uv sync --locked and source_only_review.py command
in a new local environment/output directory. Pillow 12.3.0 and THIS worktree's
renderer import paths verified. Same system interpreter/FFmpeg/fonts and
possible cache remain shared: not clean-host/cross-platform validation.
Actual fresh MP4 is byte-identical to the earlier exact copy: 732,406 bytes,
SHA256 790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e.
Render manifest, resolved lesson and VTT also compare byte-for-byte with
archived originals. Their original source baseline remains unchanged.

The documented verifier passes twelve render-source hashes, caption/movie
identity, all 1,920 timestamps and complete decode: 80s, 24fps, 1280x720,
H.264, no audio. Fresh render QA exports 39 samples; inspected native frames
840/1068/1919 (35/44.5/79.9583s): quotient/ceiling equations and final
source-only disclosure agree, with no clipping observed there. Not full
human/device playback, unseen-frame readability or speech-sync approval.
Full suite: 187 tests pass in 94.363s, no skips reported. Twenty local README link
occurrences resolve, command ordering and whitespace checks pass.

Files: README and this log ONLY. No renderer/test/model/scene/caption,
archived evidence, package/manifest, dependency/lock, notebook or research
change. Rebuilt binaries/QA remain local ignored output, not a replacement
or separately distributed review copy. Current official Pillow licence,
FFmpeg command/legal docs checked; existing external-build/font/codec terms
remain, no new tool choice, bundled assets or blanket commercial clearance.
No paid service, voice, hosting/Open Notebook deployment, publishing, merge,
PR metadata/account/sharing change, private/operator data or new automation.
Next: intended-device playback and one observed issue/release-design
recommendation. Gates remain human math/editorial/rights, accessible playback,
audio choice/retiming, source-only adoption, parent reconciliation, authorized
review route and exact-version publication approval. No technical render
blocker; successful reproduction is not a finished reviewed video.

## 26 November 2026 · separate retained studies from the review entry

Source: live PR #4 head 1288d7b7e542b4602c14076ad6d67c59ed7a5647;
isolated codex/video-* worktree with identical base tree. Read main README/
inventory, #1 README/AGENTS/ROADMAP/source registry/full FFT notebook, video
README/latest status and current handoffs. #1–4 remain open/unmerged; #4
draft with no comments/reviews. Root instructions/roadmap still live only
in #1. Continue codex/video-teaser-pacing/PR #4, no new external PR stack.

Bounded handoff improvement: move the 133-line retained-studies section
verbatim to videos/PRODUCTION_STUDIES.md. README drops 382->256 lines;
its old section heading remains as a signpost, preserving the anchor.
Review instructions before it and all reproduction/extension/math/source/
QA/gate content after it are byte-identical. Archive header identifies the
source baseline and historical/unadopted status, with a return-review link.
No dated evidence is refreshed or study adopted by the move.

Validation: five existing package tests pass in 0.021s; moved text exactly
9,102 bytes, SHA256 ac4d3bf91b9d2d5a483c3629c7a08a64f2a5754f8481456894c8becfe40245f8.
Exact prefix/suffix and heading preservation, 54 local link occurrences
(including two Markdown anchors) and whitespace pass. Checks cover local
navigation, not external access or Android/GitHub rendering. No full-suite,
render/decode, keyframe/clipping/equation, playback or audio-sync rerun.

Files: README, PRODUCTION_STUDIES and this log only. No production code,
movie, caption, manifest/package, research/notebook or dependency/lock change;
no new renderer/tool choice, licensing recertification, hosting or assumed
Open Notebook deployment. No publishing, merge, account/sharing change,
private/operator data, paid service, voice or additional automation.
Next remains one intended-device pass and one observed issue/release-design
recommendation. Human math/editorial/rights, accessible full playback,
audio choice/retiming, source-only adoption, parent reconciliation, authorized
review route and exact-version publication approval remain open. No technical
render blocker; this navigation change does not complete the video milestone.

## 25 November 2026 · evening, encoded caption-cut timing

Source: live PR #4 head 9d0280cfc7e914359b9bd7f0571bf61e4a390e8e;
isolated codex/video-* worktree with identical base tree. Read current main
README/inventory, #1 README/AGENTS/ROADMAP/source registry/full FFT notebook,
video README/latest status, source assembly and exact-copy handoff. Root
AGENTS/ROADMAP remain absent outside unmerged #1; #1–4 remain open and #4
draft with no comments/reviews. Continue existing video branch/PR #4.

Bounded increment: actual encoded caption-region comparisons at every
interior cue cut. All 36 samples at 18 cuts favor expected over adjacent
source template, including 44.5s and both ending transitions. Minimum RGB
MAE separation 162.60 levels/channel; not a perceptual/readability score.
Foreground-union masks exclude background dominance. Exact in-memory movie
snapshot and twelve source hashes checked; no new movie/caption changes.
See CAPTION_CUT_AUDIT.md and caption-cut-report.json for commands/method.

Files: caption_cut_audit.py, test_caption_cut_audit.py, the two named
fft-latency artifacts, README and this log. Fifteen focused tests pass in
0.031s, including four new boundary/early-late fixture/ambiguity/wrong-file
checks. Actual three-batch FFmpeg extraction succeeds; a second extraction
reproduces report.json byte-for-byte. Full suite: 187 pass in 95.314s, no
skips reported. Source-color generated check, report/script/approval guards
and whitespace pass. No new visual/equation/clipping/full-playback,
all-held-frame, OCR, intended-device or speech-sync evidence is claimed.

Official FFmpeg filter/legal and Pillow channel-operations/licence docs
checked today. Existing Pillow 12.3.0/uv.lock, external FFmpeg/DejaVu retained;
no bundled assets/binaries, dependency/research/notebook/old evidence change,
paid service or assumed Open Notebook deployment. No publishing, merge,
PR-metadata/account/sharing change, private/operator data or new automation.
Next: complete intended-device playback, then one observed issue or release-
design recommendation. Gates remain human math/editorial/rights, accessible
playback, audio choice/retiming, source-only adoption, parent reconciliation,
authorized review route and exact-version publication approval. No technical
render blocker; sampled technical checks do not finish the reviewed video.

## 25 November 2026 · encoded solid-caption-core check, no new cut

Source: live GitHub PR #4 head 053c1cacd2a9a0de25626ce41d7543fef59c35ef,
exact commit/tree materialized in an isolated codex/video-* worktree.
Read current main README/inventory; #1 README/AGENTS/ROADMAP/source registry/
full FFT notebook at 7905dc2b; video README/latest status, source assembly,
caption adapter and intended-color audit. Main/video branch have no root
AGENTS/ROADMAP; #1–4 remain open/unmerged, #4 draft with no comments/reviews.
Continue existing codex/video-teaser-pacing/PR #4; no new external PR stack.

One bounded gap from the source-color audit: measure four actual encoded
caption midpoints in the dense 49–61s distinctions, not another layout/copy
variant. New encoded_caption_audit.py validates the exact 732,406-byte movie
SHA256 790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e
and twelve archived source hashes. It decodes the SAME in-memory snapshot
at frames 1212/1284/1356/1428. Source-defined exact color masks eroded 3x3
select only solid caption cores; decoded RGB luminance extrema yield ratios
15.883/14.978/14.898/15.828:1. Only 108–121 foreground pixels survive per
sample; this cannot characterize thin strokes, edges or complete captions.
No color change is justified by the result alone. See ENCODED_CAPTION_AUDIT.md
and encoded-caption-report.json for method, counts, hashes and limitations.

Inspected four-row decoded 640-wide sheet and full-size stability frame;
no caption clipping/wrong active category observed in those samples. Footer
remains small and concurrent text load remains a device-review concern.
No equation occurs in this section; no fresh equation-scene review, motion/
full playback, color-managed device/streaming, OCR, speech sync or accessibility
approval claimed. This is sampled diagnostic evidence, not a finished video.

Validation: 11 focused tests pass in 0.041s, including four new core-mask,
decoded-versus-source measurement, missing-core/geometry and wrong-file
before-decode guards. Actual four-frame decoder run succeeds. Initial
unescaped filter commas caused extraction failure; fixed before accepting
the report. Retained Pillow getdata deprecation warning is non-fatal.
Full suite: 183 tests pass in 135.856s, no skips reported. Re-extraction in
a separate new directory reproduces report.json byte-for-byte. Existing
source-color generated check and whitespace check pass. No full movie
rerender/decode/timestamp revalidation is claimed for this four-frame audit.

Files: encoded_caption_audit.py, test_encoded_caption_audit.py,
fft-latency/ENCODED_CAPTION_AUDIT.md, encoded-caption-report.json, README
and this log. Four full PNGs/contact sheet are generated local ignored QA,
not committed media. No archived evidence, movie, caption/VTT/SRT, canonical
identity/package, notebook/research conclusions or dependencies/lock changed.
uv sync --locked creates a local environment with retained Pillow 12.3.0.
Current official Pillow drawing/licence and FFmpeg select/legal docs checked;
existing external system encoder/DejaVu terms remain, no blanket commercial
clearance, bundled fonts/binaries, voice, paid service or hosting assumption.

Next: intended-device normal-speed review of the exact source-only focus,
then one observed issue or release-design recommendation. Do not generate
another movie solely from this diagnostic. Exact open gates remain human
math/editorial/rights, accessible full playback/text-equivalence, audio choice/
retiming, source-only adoption, parent reconciliation, authorized review route
and exact-version publication approval. No technical render blocker, YouTube/
Substack/social publication, merge, PR metadata/account/sharing change,
private/operator data, Open Notebook deployment or additional automation.

## 24 November 2026 · full integration check after recent additions

Source: fresh PR #4 head 12c49f00b524e7bbb53323bcdf94ff1f58e3a797;
isolated codex/video-* worktree. Fetched live main/#1/#4; read current
main README, #1 AGENTS/ROADMAP/source registry/full FFT notebook at
7905dc2b, complete video README/latest log and open #1–4. Main remains
template c9fdf987 with no root AGENTS/ROADMAP; those files are also absent
on the video branch. #1–4 remain open/unmerged; #4 draft and feedback empty.
Continue existing video branch/PR #4 without a new external stack.

Bounded verification increment: recent overhead/SRT additions had focused
checks but no combined full-suite result. Created a fresh local .venv using
uv sync --locked, retaining Pillow 12.3.0 and the unchanged uv.lock. Python
3.12.14, uv 0.13.9; renderer import resolves to THIS worktree and Pillow to
its environment. The hardlink warning falls back to a successful copy
install. Same host/system interpreter/tools/fonts and possible caches are
shared; this is not a clean-host, cold-cache or cross-platform validation.

Actual full command: uv run --locked python -m unittest discover -p 'test_*.py'
from videos/. All 179 tests pass in 91.896s, with no skips reported. This
includes the new overhead cases, source-only SRT equivalence/real FFmpeg
round-trip, snapshot guards, existing renderer/source-frame checks and
encoded fixture tests. Generated overhead/transcript/contrast/review HTML/
caption-pacing/narration checks and separate Node DOM-shim logic pass.
Fifty-one distinct local link targets exist across README and four current
review/sidecar/exercise documents; this does not validate external access,
anchors, actual device rendering or the links' substantive content.

Separately ran the existing exact-copy verifier on the SAME supplied
source-only movie: SHA256 790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e,
732,406 bytes, 80s/1,920 frames/24fps/1280x720/H.264/no audio. All twelve
archived source hashes, original VTT/resolved lesson, all timestamps and
complete decode pass with system FFmpeg/FFprobe 7.1.5. No replacement file,
new full render, visual/keyframe inspection, full human/device playback,
OCR or speech-sync evidence. Existing dated evidence is not overwritten.

Files: this log ONLY. Source/tests/renderers, movies/captions/VTT/SRT,
manifests/package, notebook/research conclusions and dependencies/lock are
unchanged. No Marimo check/export rerun for this video-only validation.
Official uv locking/sync docs and Pillow licence page rechecked today;
pins retained, no new tool choice or blanket commercial/security clearance.
Existing external encoder/font/build terms remain; no bundled assets/voice,
paid service, hosting or Open Notebook deployment assumed.

Next: complete one intended-device pass of the exact source-only focus,
record an observed issue or release-design recommendation and only then
reconcile candidate/captions/package. Technical tests are not a finished
reviewed video. Open gates remain human math/editorial/rights, accessible
text/playback, audio choice/retiming, source-only adoption, parent
reconciliation, authorized review route and exact-version publication
approval. No technical render blocker, publishing, merge, PR metadata,
account/sharing change, private/operator data or additional automation.

## 24 November 2026 · equivalent basic SubRip reading track

Source: fresh PR #4 head c60940d5c6b5e1ae56100057f6604216ae23024f;
isolated codex/video-* worktree. Live main/#1/#4 fetched; main remains
template c9fdf987 without AGENTS/ROADMAP. Read main README, #1 current
instructions/roadmap/source registry/full FFT notebook at 7905dc2b,
video README/latest log, source-only VTT/config/assembly and manifest/
description conventions. #1–4 open/unmerged; #4 feedback empty. Continue
existing codex/video-teaser-pacing/PR #4, not another external PR stack.

Bounded interoperability increment: plain UTF-8 SubRip sidecar for the
SAME full source-only copy. All 19 original cue texts and start/end times
are unchanged; only cue numbers and comma-millisecond syntax are added.
Generated by existing external FFmpeg, no new production helper or text
source. Original VTT/manifest stay immutable; this new file is not passed
off as an output of the earlier render. It is an optional silent reading
track, NOT a fabricated speech transcript, accessibility certification or
adopted publication asset. Movie remains unchanged/unapproved.

Files: test_source_srt.py, fft-latency/SRT_SIDECAR.md,
fft-latency/source-only-review/fft-source-only-review.srt, README link and
this log. SRT SHA256 f11544880886b3b233fbb67e7ae37246f06fb6988b3bb0882da9a2c3381a62e4;
source VTT 3418c98bbc7fe171544ffe4298eacaa46c0297342960e76a3c69dd2f421f164e.
Reference movie remains 790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e.
Three new tests pass: pinned cue equality, all boundaries on the 24fps
timeline/contiguous 0–80s/ending, and real FFmpeg SRT-to-VTT round-trip.
The latter emits valid shorter timestamps, normalized to integer ms for
comparison. Unicode multiplication signs survive. Tests are scoped to this
archive's plain-text profile, not a general subtitle parser. Final focused
suite: 28 passes in 0.358s. No full-suite rerun; old results remain historical.

Conversion uses system FFmpeg 7.1.5; documented -n reproduction refuses
overwrite. YouTube official supported-format guidance, FFmpeg commands and
legal notes checked today; basic UTF-8 SRT support is not proof of platform
import or authorization to upload. No account/session/platform action.
Existing external-build/font/codec terms retained, no new dependency/lock,
bundled binary/asset, paid service, voice or blanket commercial clearance.
The converter's final blank cue separator is retained byte-for-byte: the
SRT-only blank-at-EOF warning is excepted; other whitespace checks pass.

No new movie encode/decode, keyframe/clip/typography inspection, complete
human/device playback or audio-sync evidence. A plain sidecar cannot remove
or resize existing burned-in text and may cause duplicate overlays if a
player auto-loads it. Player wrapping/position are not preserved. Intended-
device and assistive-tech review remain open. No notebook/research/old
renderer/source caption/package/PR-metadata edits or live deployment assumed.

Next: optional local-player import during the exact-copy device review,
record overlay state/wrapping and resolve one observed issue or adoption
decision. Exact remaining gates: human math/editorial/rights, accessible
full playback/text-equivalence, audio choice/retiming, source-only adoption,
parent reconciliation, authorized review route and exact-version publication
approval. No technical rendering blocker, publishing, merge, private/operator
data, sharing/account change or additional automation.

## 23 November 2026 · reconcile the PR opening with the one-copy handoff

Source: fresh PR #4 head cff39958e2e1a1e52bd9d24dbd732bc3c60b94e1;
isolated codex/video-* worktree. Fetched live main/#1/#4; read main
README (still template without AGENTS/ROADMAP), #1 instructions/roadmap/
source registry/full FFT notebook at 7905dc2b, full video README/latest
log, actual source-only manifest and worksheet. Open #1–4 remain unmerged;
#4 combined feedback empty. No research-checkpoint or deployment assumption.

Observed handoff inconsistency: README identifies one complete source-only
80s review, but PR #4 still had its teaser title and opened at a 15 November
caption-fit study. Bounded docs/metadata correction: new PR_HANDOFF.md is
the exact current opening, with immutable links, movie filename/size/hash,
one normal-speed intended-device request and unchanged scope/gates. PR title
now reads “FFT pilot: full source-only review and production studies”.
The complete previous body is retained VERBATIM in a labelled historical
details section, not deleted or promoted to evidence for a different copy.
Base/head branches, open/draft/unmerged state remain unchanged; no reviewer
requests, account permissions or publication action. Current summary is
review priority, not adoption of the source-only release route.

Files: fft-latency/PR_HANDOFF.md and this log only, plus PR title/body.
Six immutable source targets resolve in the inspected commit; filename,
SHA256, 732,406-byte size and 80s/1280x720/24fps/silent identity match the
archived manifest. Twenty-five focused package/source-assembly/exact-copy/
descriptive-text tests pass in 0.269s. Prior evidence is explicitly dated;
no new encode/decode, frame inspection, full/device playback or audio-sync
claim. No full-suite rerun or new helper/test/dependency/renderer/licence
choice. Existing tools, generated-copy checks and whitespace validation
remain separate from human review. No Marimo export needed for docs only.

Movie, source/canonical captions/lesson/manifests/package, old helpers,
notebooks and research conclusions untouched. No new visual assets, voice,
paid service, private data, hosting/sharing grant or automation. Historical
PR text is preserved in place, not copied into the public code repository.

Next: obtain one complete intended-device pass of the named copy and one
specific observed issue or release-design recommendation; only then
reconcile candidate/captions/package. Exact open gates remain human math/
editorial/rights, accessible text/playback review, audio choice/retiming,
source-only adoption, parent reconciliation, authorized review route and
exact-version publication approval. No technical render blocker; human/
device decisions unavailable. No YouTube/Substack/social posting, merge,
deployment or account change. Continue existing branch/PR #4, no new stack.

## 23 November 2026 · optional after-video overhead prediction

Source: fresh PR #4 head e880ac860d5240f513e40648355507640a909885;
isolated codex/video-* worktree. Fetched live main/#1/#4; main remains
template c9fdf987 without AGENTS/ROADMAP. Read its README, current #1
README/AGENTS/ROADMAP/source registry/full FFT notebook at 7905dc2b,
video README/latest log, resolved source-only lesson/descriptions, existing
playback/description and companion writing. #1–4 remain open/unmerged;
#4 combined feedback empty. Continue existing video branch/PR #4 without
another external stack. No research-checkpoint or deployment assumptions.

Bounded learning-content increment: one optional prediction/feedback check
of the no-added-overhead assumption, not another movie/renderer variant or
new review prerequisite. Same synthetic 100/20/80 ms sequential baseline;
halve Fourier time, then introduce NEW sequential overhead only on the
improved path. 8 ms gives 98 ms; the 10 ms saving is the break-even budget;
12 ms gives 102 ms, slower despite a faster component. Distractor feedback
distinguishes omitting overhead from forgetting to halve Fourier time.
Exact general criterion h<F(1-1/s), equality break-even, is derived directly.
No claim overhead stays fixed with input size or component speedup; avoid
double-counting costs already in the unchanged work. Same accuracy remains
an assumption, not a numerical-stability result or grid-readiness evidence.

Files: overhead_check.py, test_overhead_check.py,
fft-latency/{overhead-check.json,OVERHEAD_CHECK.md}, README link and log.
Content JSON is separate from a standard-library Markdown generator; the
pure exact-fraction evaluator can be reused in a future Marimo cell. No
Marimo app, export, live endpoint or changed notebook is claimed. Reference
movie/assumption identity checks and nonnegative finite-number/precision
validation reject stale scope or misleading rounded timing equalities.
Generated --check is read-only and fails on drift. No response collection.

Five new tests pass; 30 focused exercise/package/source-assembly/verifier/
descriptive-text tests pass in 0.254s. Exact cases 0/8/10/12 ms, values just
below/above break-even and the existing alternate model are checked, along
with invalid inputs, no model mutation, wrong reference/approval/assumption,
distractor/precision drift and generated-document freshness. Markdown read
through; its four-row table agrees with the exact results. No full-suite
rerun: prior 171-test result is historical, not a fresh claim. Additional
generated checks and whitespace validation run before handoff.

No new encode/decode, visual/device/playback or audio-sync review. Movie,
canonical and source-only lesson/captions/manifests/package, old helpers,
dependencies/lock, notebook sources and research conclusions unchanged.
Official Python Fraction docs and FFTW accuracy context rechecked today;
the latter is not timing evidence. No new renderer/licence choice, copied
text/assets, voices, paid service or blanket commercial clearance. Draft
content is not a validated learner assessment or accessibility certification.

Next: review this optional check or discard it independently; complete the
single intended-device movie pass and resolve one observed issue/adoption
decision before candidate/package reconciliation. No technical render
blocker. Exact remaining gates: human math/editorial/rights, accessible
full playback/text-equivalence, audio choice/retiming, source-only adoption,
parent reconciliation, authorized review route and exact-version publication
approval. No publishing, merging, sharing/account changes, private/operator
data, assumed Open Notebook deployment or additional automation.

## 22 November 2026 · snapshot input for new encoded review packs

Source: fresh PR #4 head b591022707584010e70a9188965ba4fab5ac81c4;
isolated codex/video-* worktree. Live main remains template c9fdf987;
README read; AGENTS/ROADMAP absent on main/video branch. Read current #1
instructions/roadmap/README/source registry/FFT notebook at 7905dc2b,
open #1–4 and #4 feedback (empty), full video README/latest status and
source-only assembly/rebuild/QA/verifier sources. No continuity gap.
Continue codex/video-teaser-pacing/PR #4, without another external PR stack.

Bounded tested-code increment: opt-in stable_qa.py wraps archived qa.py with
a private movie snapshot and deep-copied lesson, hashes original and snapshot
before/after decoding, and exports evidence only after checks pass. The old
helper hashes input only after generating samples; concurrent replacement
could misattribute evidence. Controlled mutation tests reproduce that risk;
no prior actual review pack is claimed to be affected. Existing source hashes
and frozen helper stay unchanged. New destination/late-collision refusal,
temporary cleanup and report-last export preserve ordinary review evidence.
Not a lock/signature/adversarial-race defense; restored temporary edits can
escape checks. I/O failure can leave an incomplete destination without a report.

Files: stable_qa.py, five regression tests in test_stable_qa.py,
fft-latency/STABLE_QA.md, README link and this log. Ten focused tests pass
in 0.771s including existing real encoded fixture integration; full suite
171 passes in 92.943s. Separate real wrapper run on the existing full source-
only review passes complete decode/all 1,920 timestamps, 39 samples/seven
sheets: SHA256 790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e,
732,406 bytes, 80s/24fps/1280x720/H.264/no audio. Existing exact-copy verifier
also passes all twelve archived sources. Native decoded 840/1320/1919
inspected: equation, latency focus, final disclosure agree; no clipping seen.
No new render or distributed movie, every-frame visual audit, normal-speed
human/device playback, OCR or speech sync. Results under ignored out/.

Locked Pillow 12.3.0/new local environment used; no dependency/lock, old
renderer, lesson/caption/VTT/manifest/package, notebook or research edits.
Official FFprobe/FFmpeg legal/Python hash docs checked; existing external
build/codec/font terms retained, no new assets, services or blanket rights
clearance. No Marimo export needed for video-only helper changes.

Next: complete intended-device review of the single source-only focus and
resolve one observed issue/adoption decision before canonical reconciliation.
No technical render blocker. Exact open gates remain human math/editorial/
rights, accessible full playback/text-equivalence, audio choice/retiming,
source-only adoption, parent reconciliation, authorized review route and
exact-version publication approval. No publishing, merge, deployment assumed,
account/sharing change, private data or additional automation.

## 22 November 2026 · one unambiguous review entry point

Source: fresh PR #4 head 03d6d5071db16febff586d791ce61d326ee414c4;
clean isolated codex/video-* worktree. Fetched main/#1/video branches;
read current main README, #1 AGENTS/ROADMAP/source registry/FFT notebook,
complete video README/latest log, canonical/source-only/caption-review
identities and relevant package tests. Main remains template
c9fdf98729379dd404afce99daad1a6aa042156e without root AGENTS/ROADMAP.
#1–4 open/unmerged; #4 combined feedback empty. Continue existing
codex/video-teaser-pacing/PR #4, not a new external PR stack.

Bounded documentation correction: README promoted the source-only copy but
also called the older v7 handoff current and led into default v7 render
commands. The entry now identifies ONE review focus, links its existing
worksheet/text alternative and gives exact filename/size/hash. A three-copy
table distinguishes source-only focus, earlier caption-layout comparison
and frozen canonical v7. Review priority does not adopt the source-only
release route; all remain unapproved. No video, script or new helper added.

Retained studies are explicitly scoped as provenance/comparisons rather
than prerequisites to giving feedback. The older handoff is labelled v7,
not the source-only handoff; default render.py, alternate scenario and
source_only_review.py commands are distinguished. Existing separately
supplied media is referenced without private links or access grants.
All 56 prior link destinations retained; all 42 local destinations resolve.
Three copy roles match recorded identities/unapproved status; focus SHA
and size match the source-only render manifest. Mathematical/source/gate
sections from Content and extension points onward remain byte-unchanged.

Files: README.md and this log only. Twenty focused package/source-copy/
descriptive-text tests pass in 0.070s. Transcript/contrast/review HTML/
pacing/narration freshness and whitespace checks pass. No full-suite rerun
for this docs-only change; the prior 166-test result is not presented as
fresh. No new render, decode, frames, timing/audio or device inspection.
Renderer/dependencies/lock, source captions/manifests, archived evidence,
notebooks and research conclusions untouched; no new licensing choice.

Next: one complete intended-device pass of the exact source-only focus,
then one specific fix or release-design decision before candidate/package
reconciliation. Exact remaining gates: human math/editorial/rights,
accessible playback, text-equivalence/assistive-tech review, audio choice/
retiming, adoption, parent reconciliation, authorized review route and
exact-version publication approval. No technical render blocker; human/
device decisions unavailable. No live lesson/Open Notebook deployment
assumed, publishing, merge, sharing/account change or new automation.

## 21 November 2026 · same-host fresh-environment rebuild

Source: fresh PR #4 head 17a066de120ddced5400229dcafab07cb6d9c128,
clean isolated codex/video-* worktree. Fetched main/#1/video branches;
read main README, #1 AGENTS/ROADMAP/source registry/FFT notebook, full video
README/latest status, assembly and source-only handoff. Main remains template
c9fdf98729379dd404afce99daad1a6aa042156e without root AGENTS/ROADMAP;
#1–4 open/unmerged, #4 feedback empty. Continue codex/video-teaser-pacing/
PR #4; no new stack. No research or Open Notebook deployment assumptions.

Bounded validation increment: install the locked dependency in a NEW local
environment and rebuild the SAME source-only review, instead of adding an
editorial variant while feedback is absent. uv sync --locked creates .venv
and installs Pillow 12.3.0; Python 3.12.14, uv 0.13.9. Verified renderer import
comes from this worktree and Pillow from its .venv. Shared system interpreter,
FFmpeg/FFprobe/fonts and possible cache remain; not a clean-host/container/
cold-cache/cross-platform test. Hardlink warning falls back to a successful
copy install, not a blocker or reason to alter dependency versions.

Full source_only_review.py render completes under ignored out/. Direct cmp
and SHA-256 prove the rebuilt MP4 equals the previously supplied movie:
790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e,
732,406 bytes, 80s/1,920 frames/24fps/1280×720/H.264/no audio. Manifest,
VTT and resolved lesson are byte-identical to checked-in originals; all
12 render-source hashes, font hashes and encoder/tool facts match. Manifest
SHA256 remains 2456b23798529acc23853d5bdb5ac521b0ef5d3fdf08160bc51e7ee122a5e13a.
Fresh QA passes complete decode and all frame timestamps, exports 39 samples/
seven sheets. Inspected fresh native 840/1068/1680/1919: equations, settled
ceiling, source disclosure/final caption agree; no clipping seen there.
Not complete human/device playback, every-frame visual or speech-sync review.

Files: CLEAN_REBUILD.md, source-only-review/rebuild-check.json, README/log.
No new permanent helper, source/lesson/caption/dependency/lock modification,
candidate replacement or separately distributed movie. All **166 tests pass
in 110.470s** in the new environment. Transcript/contrast/HTML/pacing/narration
freshness checks pass. No notebook edited; no Marimo export rerun.
Official Pillow licence and FFmpeg commands/legal rechecked; existing external
font/build/codec terms retained, no bundled runtime, paid service, asset or voice.

Next: complete intended-device playback using the existing exact-copy sheet,
review descriptive-text equivalence/assistive-tech usability and decide
source-only adoption before canonical/package reconciliation. Remaining gates:
human math/editorial/rights, accessible full playback, audio choice/retiming,
adoption, parent reconciliation, authorized review route and exact-version
publication approval. No technical render blocker; human/device decisions
unavailable. No live lesson verified or assumed; no publishing, merging,
sharing/account settings, research conclusion or automation changes.

## 21 November 2026 · descriptive text alternative for the silent pilot

Source: fresh PR #4 head 4b3a4a2ef4194801480cc7aa14041932c75b44ec,
clean isolated codex/video-* worktree. Fetched main, #1 and video heads;
read current main README, #1 AGENTS/ROADMAP/source registry/FFT notebook,
full video README/latest status, resolved source-only lesson/VTT, rendering
sources and narration brief. Main c9fdf98729379dd404afce99daad1a6aa042156e
remains template without root AGENTS/ROADMAP. #1–4 open/unmerged; #4 feedback
empty. Continue codex/video-teaser-pacing/PR #4; no new PR stack.

Bounded content increment: a descriptive text alternative for the existing
silent source-only review. Previous reading captions/optional human script
do not describe all informative visuals. Eight original scene descriptions
now accompany all 19 exact caption cues, four active-panel explanations,
equations in words, assumptions, progress-line meaning and source credits.
Endpoint arrows are not instantaneous measured totals; the dark comparison
background does not add latency. The source link is not a live lesson.
This is text for review, not speech, a new cut or accessibility certification.

Files: descriptive_transcript.py, six tests, fft-latency/{descriptive-transcript.json,
DESCRIPTIVE_TRANSCRIPT.md}, README/source-only links and log. Manual descriptions
are separate from the standard-library generator. It pins the render manifest,
movie identity, all 12 archived render sources, resolved lesson and VTT; scene
order/coverage and unadopted status are checked. Captions, times, headings,
active-panel words and source links are derived, not independently retyped.
Read-only --check rejects stale output; deliberate generation updates only
the derived document. No dependency or lockfile change.

Inspected EXISTING decoded contact sheets 01/02/04/06/07 and native samples
840/1248/1320/1680 against the new descriptions: bar layout, formula/rounding,
focus wording and source disclosure agree in these samples; no clipping seen
there. Renderer sources verify the two 3s transitions and 44.5s equation cue.
This is sampled descriptive correspondence, not fresh encoding/decode, full
normal-speed/device playback, every-frame visual inspection or speech sync.
Existing movie rehashed unchanged:
790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e.

Six final focused tests pass in 0.016s; full suite **166 pass in 191.582s**.
Tests cover all 19 contiguous cues, eight descriptions/four panels, freshness,
wrong identity/approval/coverage, source/content drift, equations/assumptions/
disclosures and no writes during --check. Contrast, review HTML, pacing,
narration and whitespace checks pass. Python 3.12.14; notebooks untouched,
so no Marimo check/export rerun. No new timing/audio validation claimed.

Official W3C WAI transcript/video-only guidance checked 21 November: describe
essential visual information as well as caption text. This draft does not
claim full equivalence or WCAG conformance. Python JSON docs/licence checked;
no new renderer/licensing choice, voice, assets, purchase or bundled runtime.
Existing external font/encoder/codec caveats retained. All copy is original;
no creator clips, transcript quotes, research conclusions or private data.

Next: review this text for visual equivalence and assistive-technology reading
alongside one complete intended-device pass of the exact source-only movie;
choose the release design before candidate/caption/package reconciliation.
Exact remaining gates: human math/editorial/rights, equivalence/assistive-tech
and full accessible playback, source-only adoption, audio choice/retiming,
parent reconciliation, authorized review route and exact-version publication
approval. No technical render blocker, but human/device decisions unavailable.
No Open Notebook/live lesson assumed; no publication, merge, sharing/account
settings, research edits or additional automation.

## 20 November 2026 · version-correct source-only playback handoff

Source: fresh PR #4 head 5abf3cca6f3544938eec16f5e5d2b08b32ed887b;
clean isolated codex/video-* worktree. Fetched remote main, video branch
and #1 branch; read current main README, #1 AGENTS/ROADMAP/source registry/
FFT notebook, complete video README/latest status and relevant review/QA
sources. Main remains template c9fdf98729379dd404afce99daad1a6aa042156e,
without root AGENTS/ROADMAP. #1–4 open/unmerged; #4 combined feedback empty.
Continue existing codex/video-teaser-pacing/PR #4; no new external PR stack.

Bounded handoff correction: existing PLAYBACK_REVIEW.md identifies the
OLDER caption-layout movie and its ending prompts. Preserve that evidence;
add SOURCE_PLAYBACK_REVIEW.md identifying the newer full source-only movie,
correct 70–75/75–80s captions, nine review windows and a public-safe response
format. The prior native smoke test is not reassigned to this new identity.
Human review can use an existing player, without code/accounts/installations.

Optional verify_source_review.py checks local movie/VTT bytes, size, pinned
manifest, resolved lesson and all 12 render-source hashes before decoding.
Reuses existing SHA/media-validation helpers without editing them. Probes
all streams/timestamps, requires one silent H.264 stream, fully decodes and
rechecks identity afterward. Optional evidence output refuses overwrite.
This is trusted repository identity, not a signature or independent content
audit. Source content/rendering and earlier evidence remain unchanged.

Actual run on fft-source-only-review.mp4 passes: 732,406 bytes, SHA256
790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e,
80s/1,920 frames/24fps/1280×720/no audio. All timestamps and complete decode
pass; no new frames/pixels visually inspected, playback observed or render
generated. copy-check.json records source/helper/movie/VTT/manifest hashes,
tool versions and false publication approval. No private review URLs/paths
or account data added to public files.

Files: verifier, nine unit tests, SOURCE_PLAYBACK_REVIEW.md, copy-check.json,
README/source-only handoff links and log. Nine focused tests pass in 0.024s;
20 companion checks pass in 0.369s; full suite **160 pass in 94.077s**.
Wrong bytes/scope/source drift/path escape, manifest changes, extra streams,
bad timestamps, decode failure, input changes during check, no-overwrite and
worksheet identity/window consistency are tested. Stored verifier/helper
hashes, contrast freshness, HTML/pacing/narration copy and whitespace pass.
No notebook edited; Marimo export not rerun for this video-only increment.

Official FFprobe commands and FFmpeg legal guidance rechecked. Existing
pinned dependencies and external font/build/codec licensing caveats retained;
no bundled binary, paid service, asset, voice or renderer/toolchain change.
No restriction retry or new player/browser prototype.

Next: one complete intended-device pass of THIS exact source-only movie;
judge 49–61s category pace and 70–80s density/disclosures, then choose the
release design before candidate/captions/package reconciliation. Exact
remaining gates: source-only adoption, human math/editorial/rights, accessible
full playback, audio choice/retiming if narrated, parent reconciliation,
authorized review route and exact-version publication approval. Human/device
decision is unavailable, not a technical rendering failure or automated pass.
No live lesson/Open Notebook deployment assumed; no research conclusions,
publication, merge, sharing/account settings or automation changed.

## 20 November 2026 · source-only text-color contrast audit

Source: freshly retrieved PR #4 head
68668c1dbd54fcd2996e3042e32481c3733fc8ef, isolated clean codex/video-* worktree.
Remote main remains c9fdf98729379dd404afce99daad1a6aa042156e (template;
no root AGENTS/ROADMAP). Read current main/#1 READMEs, #1 AGENTS/ROADMAP,
source registry/FFT notebook, full video README/latest status and relevant
rendering, caption and source-only review files. #1–4 remain open/unmerged;
#4 combined review feedback empty. Continue existing codex/video-teaser-pacing/
PR #4, no new PR stack. No Open Notebook or live-lesson deployment assumed.

Bounded increment: reproducible intended-color contrast audit of the existing
80s source-only review, not another movie/layout variant. Manually inventoried
ten actual opaque text/background combinations across original scenes,
caption/footer and source-only ending. Parse palette literals without importing
renderer/Pillow; pin render manifest SHA and validate all 12 render-source plus
resolved lesson/VTT hashes. Movie identity from that manifest:
790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e.
Movie bytes not reopened, rendered or newly visually inspected this run.

Official W3C luminance/contrast guidance checked: sRGB linearization breakpoint
0.04045, weighted luminance and (Llight+0.05)/(Ldark+0.05). Project target 4.5:1
for every inventoried text pair, without large-text exemption or rounding the
comparison. **All ten pass; minimum 7.338:1 (secondary text on panel).**
No color change warranted by this narrow result. Passing intended colors is
not encoded/streamed-pixel analysis, non-text contrast, full accessibility or
device readability. Footer stays 16px at 1280 width (nominal 8px at 640);
closing labels down to 28px (14px at half-size). Size/density remain unresolved.

Files: contrast_audit.py, seven tests, fft-latency/{contrast-spec.json,
contrast-report.json,CONTRAST_AUDIT.md}, README/log. No existing renderer,
lesson, captions, manifests, media, candidate or package changed. No new
assets/dependencies; lockfile retained. Official current Pillow licence,
FFmpeg legal and Remotion pricing rechecked; existing external encoder/font
and commercial-eligibility caveats retained, no purchase or redistribution.

Validation: seven focused tests pass (0.018s); full existing/new suite
**151 pass in 135.716s**. Contrast report freshness, review HTML,
caption-pacing/narration source-copy checks and git whitespace pass.
Tests cover formula endpoints/branches/weights, symmetry, malformed/nonopaque
colors, unrounded threshold, nonexecuting palette extraction, exact report
and provenance drift. No new timing/render/audio-sync evidence claimed.

Next: complete intended-device playback of THIS source-only review, especially
49–61s cards and 70–80s ending; judge secondary text/reading load and decide
source-only adoption before canonical/package reconciliation. Exact remaining
gates: human math/editorial/rights, accessible full playback, audio choice and
retiming if narrated, adoption/parent reconciliation, authorized review route
and exact-version publication approval. No technical rendering blocker;
actual device/editorial decisions unavailable, not replaced by automated tests.
No research conclusions/notebooks altered; no YouTube/Substack/social publish,
merge, account settings, sharing change, paid service or new automation.

## 19 November 2026 · full source-only review assembly

Source: fresh PR #4 head 0a083c1274f3792f0385c526e01d3488285ccd22;
isolated clean codex/video-* worktree. Read current main README/inventory,
#1 AGENTS/ROADMAP/source registry/FFT notebook, video README/latest status,
proposal and rendering/QA sources. Main lacks AGENTS/ROADMAP; #1–4 remain
open/unmerged, #4 combined feedback empty. Continue codex/video-teaser-pacing/
#4; no new external PR stack. Notebook source freshly fetched, blob SHA
bf6eb0d52cb3bb20f0ec2747a0648612eb1af09a matches. No live URL verified;
public-fetch deployments endpoint unsupported, not evidence of account state.

Bounded increment: ONE full 80s unadopted source-only review, evaluating the
existing fallback ending in context of the known unverified-CTA defect.
First 70s SOURCE pixels reuse larger-caption layout; no timing/arithmetic/
assumption/four-distinction change. Final 10s reuse source-only proposal.
First assembly exposed orphan description.; final assembly changes only
that cue's line break, preserving exact words and time. First encode stays
ignored/undistributed, final-only file supplied separately. No release-route
adoption, canonical replacement or silent clearing of frozen v7's live gate.

Final MP4 732,406 bytes, SHA256
790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e.
80s/1,920 frames/24fps/1280×720/H.264/no audio; full decode and all timestamps
pass. 39 cut/midpoint samples/seven sheets generated. Inspected native frames
840/1679/1680/1799/1800/1919 and reduced final sheet: equation/cuts/ending
captions legible in samples, no clipping seen, orphan removed. Dense ending
secondary text still needs device judgement. No complete normal-speed/human/
Android/accessibility/speech-sync approval; no UI restriction retry.

Files: source_only_review.py, five tests, wrapping-only JSON, SOURCE_ONLY_REVIEW.md,
source-only-review/{render-report,resolved-lesson,VTT,ending.png}, README/log.
Content and rendering separated; matching unpublished source-linked description
bound to this new identity. Frozen lesson/VTT/candidate/package, old proposals,
media and evidence untouched. Five focused tests pass in 0.358s. Final suite:
**144 pass in 166.463s**. Review HTML, caption-pacing/narration copy and
whitespace pass. Source/font/content/media hashes and baseline recorded.

Official Pillow licence/FFmpeg commands/legal checked; pinned dependencies/
lock, external font/GPL encoder retained. No bundled binary/font, new paid
service, fabricated voice, copied assets or blanket commercial clearance.
Only videos/ edited; no notebook/research changes, publishing, sharing change,
account settings, deployment, merge or automation. Open Notebook not assumed live.

Next: one complete intended-device pass of THIS copy; judge cut/reading load
and choose the release design before candidate/package reconciliation. Exact
remaining gates: source-only adoption decision; full-device/accessibility and
human math/editorial/rights; audio choice/retiming; parent reconciliation;
authorized review route; exact-version publication approval. The source-only
draft avoids implying a live app but does not deploy or verify one.

## 19 November 2026 · recovered the 101-frame encoded QA export

Source: fresh PR #4 head 62e288b77e1524c08d38a4e81e2c8a2df380801a,
clean isolated codex/video-* worktree. Read current main README/inventory,
#1 AGENTS/ROADMAP/source registry/FFT lesson, complete video README,
latest status and relevant QA/render sources. Main lacks AGENTS/ROADMAP;
#1–4 remain open/unmerged, #4 combined review feedback empty. Continue
codex/video-teaser-pacing/#4; no new external branch/PR stack.

Bounded fix: flat 101-comparison selection (1,153 chars) reproduces exit
244 / Cannot allocate memory on FFmpeg 7.1.5. Same comparisons in balanced
sum (1,353 chars) succeed. Expression structure matters; exact allocator/
parser limit not independently diagnosed. No global RAM-failure claim.
New opt-in dense_qa.py validates exact caption-review identity, reuses frozen
qa.py default probe/timestamps/decode/39 samples, then decodes all frames again
to export the full 101-sample selection. No mutation/monkeypatch of old code.
No overwrite; success only after output-count and final input-hash checks.

Files: dense_qa.py, four tests, DENSE_QA.md, dense-qa/report.json and one
original ceiling-transition sheet, README/log. Existing 80s silent MP4 SHA
d0b22d6291d0b8d9205bd5e47d7d27cbd8892f63df4a1957a7d3d5decc605142
unchanged. Both full decodes and all 1,920 timestamp checks pass; 101 PNGs/
17 sheets exported. Actual movie: all 101 PTS/pixel-MD5 pairs equal indexed
full-decode records; all 39 common PNG SHA pairs match baseline. Metadata
captions are not OCR. Report records source/input/image hashes and selection.

Inspected sheets 04/05/09/12 and native-size frames 1068/1919: transition
arrows precede settled 90/80ms, 1.25x equation appears with 44.5s cue,
no caption/footer clipping seen and final caption present. Not all samples
visually reviewed. No complete native/tablet playback, motion/pacing/stutter,
accessibility, speech sync, layout adoption or publication approval claimed.

Four focused tests pass in 0.176s; full suite **139 pass in 86.954s**.
Review HTML, caption-pacing/narration copy and whitespace checks pass.
Official FFmpeg select/expression/legal docs checked. Existing pinned
Pillow/lock, external encoder/font retained; no paid service, new dependency,
bundled asset or blanket commercial clearance. Frozen QA, renderer, canonical
lesson/VTT, old reports and all movie identities unchanged. Only videos/;
no notebook/research edits, publishing, sharing change, merge or automation.

Next: one full intended-device normal-speed pass using PLAYBACK_REVIEW.md;
record a specific defect or production-layout choice before further edits.
Exact remaining gates: usable full-size native/tablet playback; human math/
editorial/rights; audio choice/retiming; unverified Marimo destination or
explicit fallback; authorized review route; parent reconciliation;
exact-version release approval. Dense-export blocker fixed, not the small
native-monitor issue. Open Notebook deployment not assumed.

## 18 November 2026 · native import smoke test and one-copy review sheet

Source: fresh PR #4 head 7cb4f60ef0ae3ec447a8d86e4ac2e149d54205f7;
clean isolated codex/video-* worktree. Read current main README/inventory,
#1 AGENTS/ROADMAP/source registry/FFT lesson, complete video README, latest
status and relevant review/render sources. Main lacks AGENTS/ROADMAP;
#1–4 still open/unmerged; #4 combined feedback empty. Continue existing
codex/video-teaser-pacing/#4, no new external branch/PR stack.

Bounded increment: try actual native playback of the ONE existing larger-
caption review, then supply exact-version/timestamped PLAYBACK_REVIEW.md.
No new variant or encode. Rechecked MP4 hash before/after, matching
d0b22d6291d0b8d9205bd5e47d7d27cbd8892f63df4a1957a7d3d5decc605142.
Installed Kdenlive 24.12.3 / MLT 7.30.0 imported the clip, showed 80s and
HD 720p/24fps, and visibly decoded opening/baseline/changing bars/formula
as playhead advanced into 30–40s. Temporary project matched source profile.
This is native import/PARTIAL visible decoding, not a full playback pass.

Exact new blocker: clip image only 320×180 on 1364×1024 desktop; expanded
monitor stayed 320×334 including controls, normal resize attempt ineffective.
No full-size/80s/actual-Android/normal-speed timing, stutter or accessibility
approval. No permission workaround or browser-launch retry. Closed editor,
discarded only our temporary unsaved project; original MP4 unchanged. No
saved native project, screenshots, installation, speech, retiming or new media.

Files: PLAYBACK_REVIEW.md, README/log only. Sheet binds filename/hash,
contains nine source-timed review windows and public-safe feedback prompts,
distinguishes player limitations from content defects and preserves all gates.
Validation: exact movie/manifest/source identities and review time windows
checked; existing focused renderer tests and source-copy checks rerun (details
in handoff). Prior 135-test/full-decode report not represented as a fresh run.
Official Add Clip docs checked; newer docs vs installed version distinguished.
No dependency/toolchain/licence choice changed; existing caveats preserved.

Next: one full normal-speed intended-device pass using the sheet; record a
specific defect or layout choice before further edits. Exact remaining gates:
human math/editorial/rights; device/accessibility review; audio choice/retiming;
unverified Marimo destination or explicit fallback adoption; authorized review
route; parent reconciliation; exact-version release approval. Only videos/
changed; research/notebooks, frozen v7 and new review bytes untouched. No
publishing, sharing change, merge, purchase, account change or automation.
Open Notebook deployment not assumed. This partial UI test does not fully
block the ongoing project or justify inventing additional layout variants.

## 18 November 2026 · one complete caption-layout review encode

Source: fresh PR #4 head 1dfb4f7aeba73ac6d244ec5db9383cc0e58f58f4;
isolated codex/video-* worktree. Read current main README/inventory,
#1 AGENTS/ROADMAP/source registry/FFT lesson, video README/status and relevant
caption/QA sources. Main lacks AGENTS/ROADMAP; #1–4 remain open/unmerged,
#4 combined review feedback empty. Continue codex/video-teaser-pacing/#4;
no new external PR stack. No superseding review decision retrieved.

Bounded increment: integrate the tested whole-pilot 34px ink-centered captions
and balanced 70–75s break into ONE complete provisional review encode. Not
production-layout selection, adoption or a replacement for frozen v7. Ordered
words, cue times, maths, lesson/graph/source cards and original unverified Marimo
CTA unchanged; source-only ending proposal not included. No new copy variants.

Files: caption_review_render.py, three new tests, CAPTION_REVIEW_RENDER.md,
caption-review/render-report.json, README/log. Review MP4 724,266 bytes, SHA-256
d0b22d6291d0b8d9205bd5e47d7d27cbd8892f63df4a1957a7d3d5decc605142;
80s/1,920 frames/24fps/1280×720/H.264/no audio. Exact VTT bytes unchanged.
Full decode and all timestamps pass; 39 cut/midpoint samples exported. Inspected
all seven contact sheets plus native frames 840,1680,1800: no caption/footer
clipping seen, equations legible, both ending wraps fit. Not full normal-speed
human/device/accessibility review, reading-comprehension or speech-sync approval.

First encode succeeded but 101-sample QA select filter failed with Cannot
allocate memory; no successful report written. New-directory retry uses existing
39-sample selection, retains full decode/all timestamps; exact cause undiagnosed.
No overwrite, frozen QA edit or stale evidence relabelling. Three focused tests
pass; final full suite **135 pass in 91.167s**. Review HTML, caption-pacing,
narration source-copy and whitespace checks pass. Manifest includes source/font/
media hashes. Render delivered separately for private review, no public URL/access
grant in repo. Existing v7 media/identity/package and prior studies untouched.

Official FFmpeg commands/legal and Pillow licence checked; existing pinned
Pillow 12.3.0/lock, external DejaVu and external GPL/libx264 retained. No new
dependency, bundled encoder/font, paid service or blanket commercial clearance.
Only videos/ edited; no notebook/research conclusions changed. No sharing change,
publishing, merge, account mutation or automation. Open Notebook not assumed live.

Next: one normal-speed actual-device review, especially 49–61s and 70–80s,
then record specific feedback/select production treatment before identity change.
Exact blockers: human math/editorial/rights; full-device/accessibility review;
audio choice/retiming/speech sync; unverified live-Marimo CTA or explicit fallback
adoption; authorized public review route; parent reconciliation; exact-version
release approval. No further layout variants without an observed defect.

## 17 November 2026 · word-preserving balance of the 70–75 s ending

Source: fresh PR #4 head 3f7a74537ec0299a290deaaa9ab27292b59ad4b2;
isolated codex/video-* worktree. Read current main README/inventory,
#1 AGENTS/ROADMAP/source registry/FFT lesson, video README/status and
the full-pilot layout adapter. Main lacks AGENTS/ROADMAP; #1–4 still
open/unmerged, #4 combined review feedback empty. Continue existing
codex/video-teaser-pacing/#4; no new external branch/PR stack.

Closed the last study's specific orphan-line defect, not another copy
variant: enumerate fitting word-boundary splits with >=2 words per line,
minimize actual ink-width difference, deterministic width/index tie breaks.
Selected exact copy is 'Explore the fraction improved and' / 'its speedup
in our Marimo lesson.' Ink widths 582/574px (8px gap), versus greedy
1037/119px (918px). Font stays 34px, box 1120×92, window 70–75s.
The conjunction at line one's end is an explicit editorial tradeoff;
equal widths do not prove better language flow or comprehension.

Files: caption_balance.py, three tests, CAPTION_BALANCE.md,
caption-balance/report.json and comparison-640.png, README/log. Separate
adapter reuses earlier ink-bearing correction without editing prior source
or evidence. Only frames 1680..1799 supported; no other cue rebalanced.
Four separate full/half-size PNGs exported; sheet/report committed. Inspected
greedy and balanced full-size frames and both half-size panels: no caption/
footer clipping seen, orphan absent, concept graph/source details unchanged.
Neither comparison panel is the frozen 26px movie. No equation in this cue;
no new equation-scene inspection or motion/audio synchronization claimed.

Validation: three focused tests pass in 6.344s; full suite **132 pass in
170.881s**. All 120 cue frames, caption-only changed pixels, exact word
sequence, ink/balance/word-count bounds, invalid scope, deterministic sheet/
report and no-overwrite tested. Review HTML, caption-pacing/narration
--checks and whitespace pass. Source/font/image hashes recorded; image
blob equals local git hash, connected source tree compared exactly before
expected-head non-force update. Earlier source/report/identity untouched.

Pillow official drawing docs/MIT-CMU licence checked 17 November; pinned
12.3.0/lock and external DejaVu retained, no dependency, bundled encoder/
font, paid service or blanket codec/commercial-clearance claim. All edits
under videos/. Frozen media, canonical lesson/caption/VTT/package, notebooks
and research unchanged. No new MP4, speech, native/full-playback/device/
accessibility approval, private artifact link, sharing, publishing, merge,
account change or automation. Open Notebook deployment not assumed.

Next: actual-device/editorial review of both wrapped ending cues and dense
49–61s; select a single production treatment before encoding/updating
candidate identity. Avoid more copy/layout alternatives absent a specific
defect. Exact blockers: human math/editorial/rights, device/full playback,
audio choice/retiming, unverified live-Marimo CTA/destination (source-only
fallback unadopted), public-review-route authorization, stacked-parent
reconciliation and exact-version release approval. Study remains unadopted.

## 17 November 2026 · whole-pilot larger-caption layout and ink-bearing fix

Source: fresh PR #4 head 920dd609b068146e00c7f7827fc927a756e828c9;
isolated clean codex/video-* worktree. Read current main README/inventory,
#1 AGENTS/ROADMAP/source registry/FFT lesson, video README/status, renderer,
category study and identity. Main still lacks AGENTS/ROADMAP; #1–4 remain
open/unmerged and #4 combined review feedback empty. Continue existing
codex/video-teaser-pacing/#4 without a new external branch/PR stack.

Bounded extension of the four-cue study: test one consistent 34px caption
treatment against ALL 19 original cues / 1,920 source frames, without copy,
cue or canonical renderer changes. Seventeen captions fit one line; 70–75
and 75–80 s require two. Proposed box height 92 instead of 80 accommodates
91.8px line boxes. A font-only change in the old box is insufficient.
Lowest actual ink y=674.9, below the caption-box limit 682 and above the
untouched footer origin 684. Nominal 640-wide caption font 17 vs 13px;
not a CSS/accessibility standard or proof of reading comprehension.

Initial strict ink audit rejected 65.5s: advance=1119px, but negative
left bearing produced ink x=79.5 instead of >=80. Three initial focused
tests errored; no evidence was accepted from that run. Centering actual
ink rather than advance gives x=80..1200 (draw origin x=81). This edge
case is explicitly regression-tested. No silent text shrinking/clipping.

Files: caption_layout.py, test_caption_layout.py (three tests), separate
fft-latency/caption-layout.json, CAPTION_LAYOUT.md, caption-layout/report.json
and comparison-640.png, README/log. Adapter erases/redraws only caption-box
pixels in memory, without monkey-patching the production renderer. Exported
eight full-size PNGs plus a four-row before/after sheet; only sheet/report
committed. Inspected final full-size proposed 35/65.5/70/75s and all final
half-size panels. Equation/variable regions remain visible and unchanged;
no caption/footer overlap seen. Greedy 70s wrapping leaves 'lesson.' alone
on line two: an unresolved typographic weakness, NOT a polished ending.
75s needs two lines too. Footer/source details stay small; cue times unchanged.

Final validation: **129 tests pass in 125.379s**, including all 1,920 frames,
caption-only changed pixels, exact words/cue endpoints, ink/bearing bounds,
invalid input/overflow guards, deterministic report/sheet reproduction and
no-overwrite. Review HTML, caption-pacing/narration --checks and whitespace
pass. Source/font/image hashes recorded; binary blob equals local git hash.
Connected tree matched checked local tree before expected-head non-force
update. Earlier evidence/identity hashes not regenerated or relabelled.

Official Pillow drawing docs/MIT-CMU licence checked 17 November; pinned
12.3.0/lockfile and external DejaVu retained. No dependency/encoder/font
redistribution, purchase or blanket commercial/codec clearance claim. All
edits under videos/; frozen movie, canonical lesson/caption/VTT/package,
other proposals, notebooks and research untouched. No new MP4, voice,
speech-sync, native/browser/full-playback/device/accessibility approval,
private artifact link, sharing, publishing, merge, account change or automation.
No assumed Open Notebook deployment; previous public-link blocker not retried.

Next bounded step: test word-preserving balanced two-line wrapping for the
70–75s cue in this adapter, not another shortened-copy variant. Then review
both wrapped endings and the 49–61s load on an actual device before choosing
production treatment and encoding. Remaining gates: orphan-line treatment,
human math/editorial/rights, full/tablet playback, audio choice/any retiming,
unverified live-Marimo CTA/destination (source-only fallback unadopted), public
review-route authorization, parent reconciliation and exact-version release
approval. No candidate or release-status upgrade from source-fit evidence.

## 16 November 2026 · larger original-copy category captions, isolated study

Source: freshly fetched PR #4 head 1538d57e3128d75767af52c2a7e022023b2c03ea;
clean isolated codex/video-* worktree. Read current main README/inventory,
#1 AGENTS/ROADMAP/source registry/FFT lesson, video README/status, frozen
renderer, copy-fit study and candidate identity. Main lacks AGENTS/ROADMAP;
PRs #1–4 still open/unmerged, #4 combined review feedback empty. Continue
existing codex/video-teaser-pacing/#4; no new stacked branch/PR externally.

Bounded question from the previous fit study: shorter wording did not enlarge
the small caption. Tested the ORIGINAL four 49–61 s sentences at 34 px
instead of 26 px, without changing wording, cue windows or production source.
All remain one line in the existing 1120×80 caption box; nominal half-size
font 13→17 px (+30.8%). Actual glyph bounds also fit. Max study advance
971.48 px (stability). Erase/redraw only the caption box in a separate adapter;
footer, hero, context, progress and canonical renderer/data stay untouched.

Files: caption_type_study.py, three tests, fft-latency/CAPTION_TYPE.md,
caption-type/report.json and comparison-640.png, README/log. Exported eight
full-size source PNGs plus an eight-panel 640-wide-per-panel sheet. Inspected
all four proposed full-size images and all comparison panels: no visible
caption clipping; original meaning/category alignment retained. No equation
occurs in these cues; other equation scenes not re-reviewed. Larger caption
is an observed layout difference, not proof of better reading/comprehension.
Footer/context labels remain small; three-second reading load unchanged.

Validation: three focused tests pass in 3.192 s; full suite **126 pass in
47.765 s**. All 288 frames in 49–61 s render, changed-pixel bounds stay
inside the caption box, current 26px branch matches original pixels, incoming/
last outgoing cues retain exact copy, invalid frame/size rejection, actual
ink, deterministic sheet/report and no-overwrite tested. Existing review HTML,
caption-pacing --check and whitespace pass. Report records source/font/PNG
hashes. Binary blob matches local git hash; connected source tree compared
exactly before expected-head non-force update. No historical report refreshed.

Official Pillow drawing docs and MIT-CMU licence checked 16 November;
retained pinned 12.3.0/uv.lock and external DejaVu Sans, no dependency/font/
encoder redistribution or blanket codec/commercial clearance claim. No paid
service, new MP4, audio, speech sync, browser launch, full playback, actual-
tablet/accessibility review or release approval. Frozen movie, caption/VTT,
review/credit identity, proposals, notebooks and research unchanged. No private
artifact link added, sharing/publication/merge/account change or automation.
Open Notebook deployment not assumed; earlier public review-link gate not retried.

Next: actual-device comparison of original copy at larger type versus the
separate short-copy option; select one explicit production treatment, then
check 48–49/61–62 s typography transitions and encode/review before updating
candidate identity. Do not apply 34px globally: other scenes untested at that
size. Exact remaining gates: human math/editorial/rights, full/tablet playback,
audio choice and any retiming, unverified live-lesson CTA/destination (source-
only fallback unadopted), public-review-route authorization, stacked-parent
reconciliation and exact-version publication approval. Study stays unadopted.

## 15 November 2026 UTC · exact full-pilot file handoff

Source: freshly fetched PR #4 head d8c8756681e3f2e03e6a9029e6cfc6b38df0489a;
isolated codex/video-* worktree. Read current main README/inventory, #1
AGENTS/ROADMAP/source registry and FFT lesson, video README/status, full
handoff/identity and v7 audit. Main still lacks AGENTS/ROADMAP; #1–4 remain
open/unmerged, #4 issue/review/inline feedback empty. Continue existing
codex/video-teaser-pacing / draft #4, not another stacked PR or variant.

Found a concrete handoff gap: the full 80-second REVIEW sent readers back
to an earlier chat message without file-selection/access-limit guidance.
Resolved the existing full review copy, version 5, rather than creating a
duplicate. Downloaded bytes match frozen v7 SHA256
1d3050b3094f1a090954cb9c2e6ed10e90d438169e86bd2cfbc2a7f13ed74036.
Size 669,380 bytes; ffprobe counts 1,920 frames, H.264 1280×720 at 24 fps,
80.000 seconds, no audio streams. FFmpeg 7.1.5 complete decode with
-xerror succeeds. This checks identity/decodability, not editorial playback.

Files: README.md and fft-latency/REVIEW.md now identify the exact full copy,
distinguish it from teasers and explain private access/approval limits;
fft-latency/review-file.json records observed identity/probe/decode facts;
test_package.py adds one narrow offline identity/private-link exclusion guard.
Private review links are excluded from this public change, not published
or replaced with a public upload. Ask for the exact hash-matching copy
through an authorized review route. No sharing changed; viewer-side sign-in/
playback untested. A public review destination still requires authorization.

Validation: five packaging tests pass (0.027 s), full suite **123 pass in
56.276 s**; caption-pacing/narration --checks, review-player HTML check,
Node logic and git diff --check pass. Initial attempt put file metadata
in review-version.json; eight provenance checks correctly rejected its
changed hash. Restored that frozen file byte-for-byte and kept new file data
separate; no historical evidence regenerated.
All edits under videos/; no renderer/lesson/caption/VTT/credit snapshot,
lockfile, dependency, assets, notebooks or research changes. No new movie,
audio, clipping/equation inspection, timing, speech-sync, browser or actual-
device review claimed. Existing source licences/tool choice retained, no
purchase, redistribution or blanket commercial-clearance claim.

Next: use the identified full private copy for normal-speed actual-device
review, especially 49–61 s, and record the first confusing timestamp plus
audio-format decision. Exact blockers remain human math/editorial/rights,
tablet/readability and full-playback approval; unverified live-lesson CTA /
destination (source-only alternative still unadopted); stacked-parent
reconciliation and exact-version publication approval. No public upload,
Substack/social post, merge, account change, assumed Open Notebook
deployment or new automation. This increment verifies/selects the review
file, not a public access path, a finished reviewed release or adoption of
shorter caption proposals. A public-link placement remains blocked pending
explicit authorization; no private artifact access reference is added.

## 15 November 2026 · isolated stability-caption fit comparison

Fresh PR #4 head c08b87e3f63443a778eb27fc6e1ef1ab632ccb4b; isolated
fetched codex/video-* worktree. Read current main README/inventory,
#1 AGENTS/ROADMAP/source registry, video README/status, caption proposals/
audit and actual renderer/text-fit tests. AGENTS/ROADMAP absent on main;
PRs #1–4 remain open/unmerged; #4 issue/review/inline feedback empty.
Continue codex/video-teaser-pacing / draft #4, not a new PR stack.

Files: caption_fit.py and four tests, CAPTION_FIT.md, caption-fit/report.json,
two fresh 640×360 PNGs, README/log. Separate in-memory deep copy changes
ONLY the unadopted stability caption at 52–55 s, no global/source mutation.
Both original/proposed source images rendered at 1280 and 640; inspected
all four stills, no clipping seen. Both captions remain ONE line at 26 px
source / nominal 13 px half-size. Text advances 742.875→602.0625 px,
code points 55→46; actual ink boxes fit. Shorter copy does NOT enlarge
text or free a line, nor prove better comprehension/three-second pacing.
Large active description/context unchanged; small caption/footer concern
remains. No equation in this cue; other equation scenes not re-reviewed.

Validation: four focused tests pass in 1.981 s; full suite **122 pass in
85.224 s**. All 72 cue frames render; changed pixels confined to caption
band, cue boundaries/invalid indices, one-field data isolation, actual ink,
source/font/image identities, deterministic still reproduction and
no-overwrite tested. Audit/narration --checks, review-player/Node and
whitespace pass. Report includes four PNG hashes; two reduced previews
committed, full-size stills reproducible output. Not encoded/OCR evidence.

Official Pillow drawing/MIT-CMU licence docs checked 15 November;
retained pinned Pillow 12.3.0 and external DejaVu fonts (hashes recorded),
no new dependency/lock change/bundled binary/assets/paid service or blanket
commercial/codec/font clearance. Source/connected tree compared exactly;
expected-head fast-forward, no force. All edits under videos/. No new
MP4/audio, decoded/full playback/device/accessibility/speech-sync review.
Frozen media/lesson/captions/VTT/proposals/package, narration/adoption
choices, notebooks and research untouched; browser permission not retried.
Next: actual-device review of existing 49–61 s; choose copy and whether
type/hierarchy also needs revision, then controlled candidate/caption/
review/package update and encoded/full review if adopted. Existing
destination/live-lesson gate unless explicitly changed, human math/
editorial/rights approval, audio choice, parent reconciliation and exact-
version publication approval remain open. No publication, merge, hosting,
assumed Open Notebook deployment, account change or new automation.

## 15 November 2026 · full-pilot caption audit and shorter copy proposals

Source: fresh PR #4 head 85f1868ea816a52c581ed64cbde3d21b567a40c4;
isolated fetched worktree. Read main README, #1 AGENTS/ROADMAP/source
registry, video README/status, v7 focus audit and canonical cue generation.
AGENTS/ROADMAP remain absent on main; PRs #1–4 open/unmerged and #4
issue/review/inline feedback empty. Continue codex/video-teaser-pacing/#4.

Files: caption_pacing.py, test_caption_pacing.py, caption-proposals.json,
derived CAPTION_PACING.md and caption-pacing-report.json, README/log.
Audited all 19 canonical cues: 1001 Unicode code points / 160 whitespace
tokens. Highest caption CPS are the four 49–61 s category cues; peak
52–55 s is 55/3=18.33. Four original shorter proposals reduce their
combined count 213→166 without changing target windows. Numerical
stability remains explicitly numerical; all four questions remain separate.
These are UNADOPTED copy proposals, not validated reading-speed limits,
WCAG compliance, total screen-load measurement or proof of comprehension.

Validation: four focused tests pass in 0.004 s; full suite **118 pass in
54.428 s**. Audit/script generated --checks, review-player/Node and whitespace
checks pass. Tests cover rational cue/count arithmetic, Unicode/symbol
definition, all-cue coverage/ranking, shorter equal-duration proposals,
generated report/source hashes and unapproved status. Official W3C caption
guidance and Python Fraction/licence docs checked 15 November. Existing
dependencies/lock and renderer retained; no binary/asset bundle, new paid
service or blanket commercial/codec rights clearance. Exact staged/connected
tree comparison and expected-head fast-forward used; all edits in videos/.

No new render, frame/equation/clipping/device/playback/audio-sync review;
previous visual evidence stays dated. Frozen movie/lesson/captions/VTT,
narration choice, ending/source-only adoption, release package, notebooks
and research unchanged. No browser permission retry, assumed Open Notebook
deployment, publishing, merge, hosting/settings change or new automation.
Next: device review of existing 49–61 s concurrent reading load. Only if
copy is chosen, migrate lesson/captions/review/package together, rerender
and inspect encoded cuts. Device/editorial/math/rights approval, audio and
destination choices, live-lesson gate unless explicitly changed, parent
reconciliation and exact-version publication approval remain unresolved.

## 14 November 2026 · optional human-recording script

Fresh remote PR #4 head fa1d45046df8a462f3b92c9b4f36b8ea5e2fca4a;
isolated fetched codex/video-* worktree. Read current main README/root
inventory (AGENTS/ROADMAP absent there), unmerged #1 instructions/ROADMAP/
source registry, video README/status, full REVIEW/script/storyboard/lesson
and narration-related handoffs. PRs #1–4 remain open/unmerged; #4 issue,
review and inline comments empty. Existing script was a reading transcript,
not separate recording copy. Continue codex/video-teaser-pacing / draft #4.

Bounded increment: optional NARRATION_BRIEF.md, editable narration.json,
derived NARRATION_SCRIPT.md, narration_script.py and four tests, README
link/log. Original 154-word human-read rehearsal for the SAME 80 s lesson:
19 provisional cue windows, two planned one-second pauses, pronounced
numbers/quotients, four explicit assumptions and separate complexity/
stability/latency/readiness lines. Synthetic/no-new-algorithm-benchmark/
no-real-time-grid-readiness limitations and connected concept placement
retained. No narrator, recording method/service or audio-format decision
is presumed; no voice recorded, synthesized, cloned or impersonated.

Mechanical accounting: 154 words / 80 s =115.50 wpm; 118.46 excluding
two planned pause seconds; maximum individual cue 140 wpm, below our
draft 160 wpm budget. This is planning arithmetic, not measured speech,
validated accessibility, speaking pace or comprehension. Producer checked
script numbers and focus windows against current lesson/storyboard:
90 ms after bar settles; ceiling quotient at 44.5 s; categories in order.
No new render/frame/clipping/equation inspection or audio/caption sync.
The brief flags actual concurrent-copy mismatch at 22–26 s and requires
new captions aligned to a real consented recording, not the silent cues.

Destination-neutral rehearsal ending does NOT resolve the frozen visual
live-lesson CTA, choose an adoption route, or approve the source-only
alternative. No new movie, adopted soundtrack, replacement canonical
captions, release package or public destination. Frozen full v7, teasers,
curves movie, source-only excerpt, lesson/math model/render helpers,
review/package/description/deployment handoff, notebooks and research
unchanged. Independent NS audit gate remains. All files under videos/.

Validation: four focused tests pass in 0.016 s; final full suite **114
tests pass in 100.552 s**. Generated script --check, existing review-player
--check, Node logic and whitespace checks pass. Tests cover exact 19 cue
windows, pauses/rates, changed movie/lesson/timing/approval identity,
bad pauses/over-budget copy, generated-text identity and assumption/
disclaimer wording. Source baseline and frozen movie/lesson hashes in
data; no dependency/pin/uv.lock change. Python runtime 3.12.14; official
JSON/license docs and FFTW accuracy context rechecked 14 November.
Latest docs differ from retained runtime; no binary/asset/audio engine
bundle or blanket commercial/codec/recording-rights clearance. No paid
service. No browser permission retry/bypass; no Marimo export for unchanged
notebooks. Exact tested tree comparison and expected-head fast-forward,
never force, are used for the connected commit.

Next: editorially review this concrete script and choose silent versus
authorized human narration. If chosen, obtain a consented read, log actual
timings/breaths, then separately build/review an audio candidate with
speech-aligned captions and a controlled ending/package identity. No
consented narrator/audio file currently supplied. Device reading-load,
destination/live-lesson gate unless explicitly changed, math/editorial/
rights/parent reconciliation and exact-version publication approval remain
open. No publishing, merge, hosting, account change or new automation.

## 14 November 2026 · exact-copy verification for ending excerpt

Fresh fetched PR #4 head cb999cec97edb70705cabc6a24bdd9695ae95b8c;
isolated codex/video-* worktree. Read current main README/root inventory
(AGENTS/ROADMAP absent there), unmerged #1 instructions/ROADMAP/source
registry, current video README/status, excerpt handoff/render report and
QA implementation. Open PRs #1–4 remain unmerged; no new #4 feedback.
Continue on codex/video-teaser-pacing / draft PR #4, no extra PR stack.

Bounded increment: verify_source_ending.py, six tests, new
source-ending-excerpt/verification-report.json, excerpt handoff command/
trust-boundary documentation, README link and this log. Checks an existing
local movie rather than generating another unapproved video variant.
SHA256 movie/caption matching and eight recorded source hashes checked
before decoder invocation; source paths restricted to videos/. Verifies
unadopted/silent/excerpt timeline, independently probes every timestamp,
dimensions/rates/codec/duration/single stream and fully decodes with
FFmpeg -xerror. Optional JSON output refuses overwrite. No network fetch,
upload, browser, automatic feedback post or approval from this checker.

Actual existing MP4 c6735b9bc729204db6c6238ecda204d22643489807a918dee92c8115eee65f79
passes: H.264 1280×720, 24 fps, 240 frames, 10.000 s, no audio; all frame
timestamps and full decode verified anew. Matching VTT and all eight
source files pass. Evidence records movie/caption/render-report/verifier
hashes and actual FFmpeg/ffprobe 7.1.5-0+deb13u1 versions. Report's
source_commit remains the rendering baseline 879cf7b…, distinct from
this run's cb999ce… verification baseline. No new MP4 or visual change.

Validation: six focused tests pass in 0.005 s; final full suite **110 tests
pass in 61.978 s**. Wrong movie/captions, source drift/empty evidence/path
escape, claimed approval/audio/timeline drift, pre-decoder rejection and
pre-verification no-overwrite covered. Fixtures are not media; real decode
is the separate actual-file check. Existing review-player --check and Node
logic pass; whitespace check passes. Trusted repo evidence is not a digital
signature: changing both reference report and movie redefines that evidence.
No OCR, fresh visual/frame/equation inspection, speech sync, continuous human
playback or device/comprehension/rights/adoption certification is claimed.
Earlier inspected frames and dense-text concern remain the visual evidence.

Official ffprobe and FFmpeg legal docs checked 14 November; retained pinned
environment and external GPL-enabled tools, no new dependency/lock change,
bundled binary/font, commercial/codec clearance or paid service. No optional
browser permission retry/bypass; not needed for local verification. No
notebook changes, so no Marimo check/export rerun. All changed files under
videos/; tested local tree compared to connected tree before expected-head
fast-forward, never force. Full pilot/teasers/curves/old report/captions/
lesson/review/package/description/deployment handoff and research untouched.

Next: actual-device reading-load review of the SAME ending excerpt and owner
decision on source-only route versus retaining live-lesson dependency.
Adoption still requires controlled full-candidate/caption/review/package
update, full playback and math/editorial/rights/exact-version approval.
Audio choice and stacked-parent reconciliation remain open. No publishing,
merge, hosting, account change or new automation.

## 13 November 2026 · source-only ending encoded excerpt

Fresh remote PR #4 head 879cf7b13eb9a4cb4af3889803e41da26d31e869;
isolated fetched worktree. Read main README, unmerged PR #1 instructions/
ROADMAP/source registry, current video README/status and source-only proposal/
renderer/QA sources. PRs #1–4 still open/unmerged; no #4 human feedback.
Only codex/video-teaser-pacing / draft PR #4 is updated, no new PR stack.

Bounded increment: separate fft_source_endcard_media.py wrapper and four
tests; SOURCE_ENDCARD_EXCERPT.md; matching excerpt-relative VTT, encoded
render-report.json and two 640-wide decoded previews in source-ending-excerpt/;
README link/log. Original 70–80 s proposal maps to 0–10 s, with its caption
cut at frame 120 / 5 s. Two static states, no animation or narration. Source
content remains separate in the unchanged source-endcard.json. No new maths,
telemetry or claimed live app. The first milestone remains the full pilot.

New silent MP4 SHA256 c6735b9bc729204db6c6238ecda204d22643489807a918dee92c8115eee65f79,
1280×720 H.264, 24 fps, 240 frames, exactly 10.000 s, no audio streams.
Complete decode and all 240 expected timestamps verified; ten decoded sample
frames generated. Inspected frames 0/119/120/239 at 1280, 119/120/239 at 640.
Correct caption cut and final state; no clipping observed in those samples.
No equation on this card; earlier arithmetic/equation frames not re-reviewed.
Readable fit is not audience comprehension: simultaneous reading load and
28 px source / 14 px reduced secondary type need actual-device/human review.
No continuous human playback or speech/caption synchronization claimed.

Validation: four focused tests pass in 0.071 s; final full suite **104 tests
pass in 67.853 s**. Review-player --check, Node logic and whitespace checks
pass. Tests cover every excerpt frame/cue mapping, generated VTT identity,
stored source/caption/media evidence and no-overwrite guard. Stored report
checks do not rerender/OCR the movie. Source/font/uv.lock hashes recorded.
Official FFmpeg encoding/probe/legal docs inspected 13 November; retained
external 7.1.5-0+deb13u1 GPL-enabled libx264 build, pinned Pillow 12.3.0 and
DejaVu fonts. No bundled tool/font binary, new dependency, paid service or
blanket commercial/codec rights clearance. Optional browser-launch permission
blocker not retried/bypassed; local encoding available. Notebooks unchanged,
so no Marimo check/export rerun. Public review copy linked in excerpt handoff.

UNADOPTED technical excerpt only. Frozen 80 s v7, both teaser candidates,
curves movie, canonical lesson/captions/review/package/description placeholder,
deployment handoff and research conclusions untouched. Existing live-lesson
release gate remains; no source-only design adoption inferred from rendering.
All changes under videos/; expected-head update and exact tree check required.

Next: actual-device review of this exact excerpt's reading load and owner
decision on source-only route versus retaining interactive-lesson dependency.
If adopted, separately update full candidate/captions/review/package together,
rerender and obtain full playback/math/editorial/rights/exact-version approval.
Audio choice and stacked-parent reconciliation remain open. No account,
hosting, publishing, merge or automation change.

## 13 November 2026 · full-pilot source-only ending proposal

Fresh PR #4 head 368ddab0d0f3cbb4388e5d0b6784add5a92f0a83; isolated
worktree from fetched exact remote commit. Read current main README,
unmerged #1 AGENTS/ROADMAP/source registry, current video README/status,
full pilot REVIEW/storyboard/LESSON_LINK and relevant rendering/content
sources. Open PRs #1–4 unchanged/unmerged; no #4 human feedback. Returned
to the 80-second first milestone instead of another teaser timing variant.
Only codex/video-teaser-pacing / draft PR #4 is updated, no new PR stack.

Concrete increment: SOURCE_ENDCARD.md, source-endcard.json, separate
fft_source_endcard.py and four tests, source-endcard/report.json and four
original PNGs (two caption states at 1280 and 640 width), README link/log.
Proposal covers only 70–80 s, two five-second caption windows, bound to
full FFT v7 hash 1d3050b3…d74036. Text clearly distinguishes public Python/
Marimo SOURCE CODE from a live interactive app. Concept path and synthetic/
no-grid-readiness limitations retained. Proposed description links are
explicitly conditional on adoption, not already-published destinations.

Public notebook fetched fresh at immutable commit 7905dc2b30ad9c05436f4db4a03d9cfe34224ffc,
returned blob bf6eb0d52cb3bb20f0ec2747a0648612eb1af09a. It contains the
model/sliders/prediction feedback. This verifies available code only, not
a running lesson or tablet/Pages readiness. No new deployment/settings
audit, guessed Pages address or Open Notebook service claim. Existing
LESSON_LINK.md is dated evidence, not treated as current account diagnosis.

This is an UNADOPTED alternative release design, not clearing or silently
removing the live-lesson gate. Frozen full/teaser/curves videos, canonical
captions, lesson/models, old render helpers/review identity/description
placeholder/package and deployment handoff remain unchanged. No account,
workflow, publishing, notebook, dependency/pin/uv.lock or research change.

Validation: four focused tests pass in 0.058 s. Final full suite **100 tests
pass in 134.009 s**; review-player --check, Node logic checks and whitespace
check pass. New tests cover all 240 half-open frame indices (mapping to
two static states), actual ink bounds/minimum type size, source-only and
frozen pilot identity, source/image hashes and no-overwrite output guard.
Both 1280×720 and both 640×360 stills inspected; no clipping found there.
Minimum font 28 px (14 px at 640 width) is a design budget, not device
accessibility/comprehension evidence. Secondary credits and simultaneous
reading load remain a real-tablet/human judgement. No new MP4, encoded
review, speech/audio timing, browser test or approval. Earlier browser
socket-permission blocker was not retried or bypassed; local still rendering
is unaffected. No Marimo check/export rerun: notebooks untouched.

Official Pillow drawing/license docs and FFTW accuracy context checked
13 November; retained pinned Pillow 12.3.0 and external DejaVu notices.
Current stable docs show 13.0.0; no runtime upgrade or bundled font/tool
binary. Source/font/image hashes recorded. Original code visuals only,
no creator footage/music/voice/assets, paid service or blanket commercial
clearance. All changed paths remain under videos/; connected tree checked
against tested local tree before expected-head update, no force push.

Next: decision on keeping the interactive-lesson dependency versus adopting
the labelled source-only release route. If adopted, update the complete
candidate/captions/review/package identities together, rerender, inspect
encoded/full playback and get exact-version approval; do not silently
overwrite v7. Before a choice, this is a concrete fallback, not an adopted
replacement. Full human/device/math/editorial/rights review, audio and
destination decisions, stacked-parent reconciliation and publication
approval remain open. No publishing/merge/account change/new automation.

## 12 November 2026 · optional local comparison-review prototype

Fresh remote PR #4 head 60c09d44da94f88fe43915b9806211a6b3419620;
isolated worktree at that commit. Read current main README, confirmed
AGENTS/ROADMAP absent there, read unmerged #1 instructions/
roadmap/source registry, current video README/status, timing and encoded
comparison sources and all open PR metadata (#1–4). No #4 human discussion
feedback. Heads #1 7905dc2b, #2 97c8aea3 and #3 23aa5b2 remain unchanged.
Only codex/video-teaser-pacing / draft PR #4 is updated; no new branch stack.

Delivered optional review aid, not another movie/timing variant:
fft_review_player.py, test_fft_review_player.py, test_review_player_logic.cjs,
fft-latency/review-player-template.html, generated review-player.html,
LOCAL_REVIEW.md, README link and this log. Framework/network-free single
HTML uses frozen candidate identities from JSON, local SHA-256, native
media controls, 22 s shortcut and paused-time issue notes. JSON export
contains candidate identities, provisional preference and explicitly
self-reported playback; publication_approved is always false. No reviewer
name/path collection, local/session storage, upload or automatic GitHub post.
Notes are volatile until explicitly downloaded. CSP disallows connections;
unknown bytes/oversize selection and duration mismatches are blocked in code.
Text is inserted with textContent, not interpreted HTML. No real user
feedback or private/operator data is included in tests or public sources.

Final full Python suite: **96 tests pass in 147.049 s**. Generated-player
--check, Node logic checks and git diff --check pass. Connected commit tree
is checked against the tested local tree before expected-head branch update.
Three new Python tests cover generated identity/static guards/controls.
Built-in Node 24.22.1 DOM-shim logic checks pass for unknown/oversize
rejection, fixture switch/seek/timestamped literal-text note, false-approval
export, duration mismatch and object-URL cleanup. Matching candidate state
is injected in this fixture, not a verified real-browser file acceptance.

Browser validation is explicitly BLOCKED, not passed: bundled Playwright
browser executable absent; installed Chromium launch fails at its process-
singleton socket with Operation not permitted. Stopped without permission
workaround or browser download. No screenshot, real-browser clipping/native
media/hash acceptance, keyboard/screen-reader, continuous playback or actual
tablet usability claim. Static/DOM-shim checks cannot replace those reviews.
This optional aid must not block using the original MP4s/native player.

All eight changed paths are under videos/. No video, caption, timing data,
lesson/model/old-render helper, dependency/lockfile, notebook or research
change. No new render/encoded QA or audio-sync claim. No Marimo check/export
rerun because notebooks are untouched. No third-party runtime dependency:
HTML uses browser APIs; Python standard library generator; optional logic
test uses Node built-ins. MDN digest/object-URL/currentTime docs rechecked
12 November; API mechanism evidence, not device compatibility clearance.
Original interface code, no copied creator assets, voice, paid service or
assumed Open Notebook deployment. No hosting or account configuration.

Next bounded action: permitted real-browser smoke test before relying on
the aid, then complete 28/34-second tablet comparison and timestamped
feedback. Use native playback/manual notes if browser/file support is
unsuitable. Full human/device, independent math/editorial/rights review,
audio/public destinations, stacked-parent reconciliation and exact-version
publication approval remain open. FFT v7 remains the first release milestone.
No YouTube/Substack/social publication, merge or new automation.

## 12 November 2026 · encoded slower FFT teaser comparison

Fresh PR #4 head c1a0bf873111dbd73b161bcb17815fa6cf2aba29; isolated
worktree from fetched exact remote commit. Read current main README and
confirmed AGENTS/ROADMAP absent there, read #1 instructions/roadmap/source
registry, video README/status, lesson and pacing/render sources. Open PRs
#1–4 remain unmerged; #4 has no human discussion feedback. Prior parent
heads #1 7905dc2b, #2 97c8aea3, #3 23aa5b2 unchanged. Work updates only
codex/video-teaser-pacing / draft PR #4, stacked on #3, not other branches.

Delivered fft_teaser_slow_media.py, test_fft_teaser_slow_media.py,
fft-latency/TEASER_SLOW_RENDER.md, teaser-slower-render/candidate.json,
render-report.json, matching rendered reading-track VTT, two decoded PNGs,
README link and this log. Existing timing proposal remains dated history.
New wrapper retains frozen helpers and uses the tested source-time adapter.
No retiming/graphics/model/dependency changes beyond the already proposed
34-second comparison. All new/modified files are under videos/.

Output: H.264, 1080×1920, 24 fps, 816 frames, 34.000 s, 461078 bytes,
no audio/extra streams. Complete decode and every-frame timestamps,
count/rates/dimensions/duration pass. SHA256
7651d3e43a027947cf44efce39ecd76c14700e02df98a6d6a377fcdfde28405d.
Owner review copy saved separately; no public video/lesson URL or Git movie.
Rendered VTT is a silent reading track, not aligned speech. Report includes
exact source/tool/font hashes and 29 decoded sample records; expected
captions are mapped source metadata, not OCR. Local sample paths in report
are not all committed; only result/end 360-wide PNGs are included.

Actually inspected 18 decoded 360-wide samples on three chronological cut
sheets: 0,95,96,191,192,287,288,407,408,527,528,599,600,671,672,743,744,815;
also full-resolution result 288 and ending 815. No clipping/caption-focus
mismatch found there. Closing focuses switch at 22,25,28,31 s; original
synthetic label, 20+80→10+80=90 arithmetic and four assumptions retained.
Result PNG is byte-identical to prior decoded result; ending is separately
decoded from this encode. This is sampled inspection, not continuous human
playback, actual-tablet, accessibility/comprehension or audio-sync review.
Secondary source/synthetic notes remain small at 360. Three-second holds
are an alternative for feedback, not evidence of better learning outcomes.

Final full suite: **93 tests pass in 34.090 s**. Four new tests cover 34 s
versus 28 s format and bad timestamps, incoming caption/focus cuts,
no-overwrite/input guards, frozen candidate/source/report/VTT identity.
Existing 89 regressions retained; pacing --check and whitespace check pass.
No notebook edits; Marimo check/export not rerun. Frozen 28-second teaser,
80-second FFT v7, curves movie, old helpers/lessons/VTTs, dependency pins/
uv.lock and research unchanged. Tested tree is verified before branch update.

Official FFmpeg/FFprobe docs and licensing rechecked 12 November; external
7.1.5 GPL/libx264 build, pinned Pillow 12.3.0 and system DejaVu notices
retained. No binary/font bundle, new dependency, blanket commercial/codec
clearance, paid service, copied footage/music or fabricated voice. FFTW
authors' accuracy context rechecked; synthetic timing is not a new FFT or
grid readiness claim. No private/operator data or Open Notebook deployment.

Next: complete 28- versus 34-second tablet playback and timestamped feedback,
then fix one observed issue rather than generate a third timing variant.
No technical render blocker. Actual-device/full human, independent math/
editorial/rights review, audio/public destinations, stacked-parent
reconciliation and explicit exact-version publication approval remain
unchecked. FFT v7 stays the first release milestone. No YouTube/Substack/
social publishing, merge, account setting change or new automation.

## 11 November 2026 · measured closing load and slower timing alternative

Fresh source: PR #3 head 23aa5b2ab3ec88d07a39251c2ba01c95305468e1.
Fetched origin, inspected current main README (template), #1 README/AGENTS/
ROADMAP/source registry at 7905dc2b, video README/status, teaser lesson,
script/layouts/render handoff and all open PR metadata (#1–3) plus #3
discussion. No newer human timing feedback found. AGENTS/ROADMAP remain
absent on main and video branch; #1 still unmerged. Existing #2 and #3
branches are untouched. Work is isolated on codex/video-teaser-pacing,
stacked on #3 for narrow review, not a request to merge the stack.

Delivered fft_teaser_pacing.py, test_fft_teaser_pacing.py,
fft-latency/teaser-pacing.json, generated TEASER_PACING.md,
teaser-pacing-report.json and teaser-pacing.vtt, plus README link and log.
Report records source commit, frozen MP4 identity and source-file hashes.
New timing preserves 0–22 s and doubles four final focus holds 1.5→3 s:
34 seconds / 816 proposed frames at 24 fps. The frame adapter reuses exact
original renderer pixels at mapped times without changing frozen helpers.

Mechanical reading-load audit: 34 persistent whitespace tokens (including
11-token caption) plus 10 changing description tokens. Persistent text is
counted once, not recharged to each focus. Description-only token/second
rates halve; neither metric predicts reading time or comprehension. No
new numerical threshold or evidence of better learner outcomes is claimed.

Validation: four focused tests pass in 0.545 s; full suite **89 tests pass
in 54.854 s**. New tests check all 816 mapped times, exact incoming cuts,
12 pixel-identical source-frame comparisons with actual glyph-fit checks,
invalid indices, cue coverage, rates and generated-source identity/drift.
Alternative --check, original teaser --check and git diff --check pass.
This is source-frame verification, not fresh encoded pixel inspection,
continuous playback or tablet/accessibility review. No new MP4 or audio;
the matching alternative VTT is explicitly unrendered and not speech.
No technical encode blocker: bounded output is a tested timing storyboard.

All changed files under videos/. Full FFT v7, 28-second frozen teaser,
curves candidate, original captions/lesson/models/renderers, dependency
pins/uv.lock, Marimo notebooks and research conclusions unchanged. No
Marimo check/export rerun because no notebook changed. Existing pinned
Pillow 12.3.0 path retained; current official ImageDraw/license pages
rechecked (stable docs now 13.0.0). No new assets/fonts/tool binaries,
copied footage or fabricated voice, blanket commercial clearance, private
data or assumed Open Notebook deployment.

Next bounded action: encode the 34-second alternative into a new directory,
verify full decode/timestamps and inspect cut/end frames before comparison
playback. Human/editorial/math/rights and actual-device review, audio and
public destinations, stacked-parent reconciliation and explicit exact-version
publication approval remain gates. FFT v7 remains the first 60–90-second
milestone. Nothing published, merged or scheduled; no account changes.

## 11 November 2026 · first complete silent FFT teaser encode

Fresh remote PR #3 head `61f11c05c8c47011eb93645bd074075272b9da32`,
isolated worktree at that exact commit. Read current main README (template),
confirmed AGENTS/ROADMAP absent on main, then read unmerged #1 instructions/
roadmap and lesson at unchanged `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`.
Read video README/status/layout/teaser sources, open PR inventory #1–3,
their metadata and #3 discussion; no newer human feedback identified.
Main c9fdf987 and parent FFT #2 97c8aea3 unchanged/unmerged. Changes target
existing codex/video-curves-storyboard / draft PR #3; only videos/ touched.

Completed previous next step: fft_teaser_media.py encodes the unchanged
six-scene source frames and performs complete decoded QA. Separate wrapper
because study_media.py is landscape-only; no old helper or frozen source
asset modified. Added test_fft_teaser_media.py, TEASER_RENDER.md,
teaser-render/candidate.json, render-report.json, matching silent VTT and
two decoded 360-wide PNGs; README/TEASER/layout pages link current status.
Historical source JSON/provisional VTT preserved, not silently relabelled.

Actual output: H.264, 1080×1920, 24 fps, 672 frames, 28.000 s, no audio,
383383 bytes. Complete stream decode and every-frame timestamp, dimensions,
count/rates, duration and one-video/no-audio-stream checks pass. SHA256
1ad0c7ed5ed0de7f14b0723ef3af37ab4e22b5c7616391a744c8a6fd136b4f50.
Owner review copy saved separately, not a public upload or Git binary.
Report records starting commit, exact modified code/data and font hashes,
Pillow and external FFmpeg/FFprobe versions; captions are source metadata,
not OCR or a claim of automatic semantic/pixel source identification.

Twenty-nine decoded samples exported. Inspected 18 at 360 width around
scene/focus cuts and end (IDs listed in TEASER_RENDER.md), plus result 288
and ending 671 at full size. No clipping or caption/cut mismatch found in
inspected samples; original synthetic 20+80→10+80=90, labels, assumptions
and scope/source roles retained. Synthetic/source notes remain small at
360; closing 1.5-second focuses need full human/tablet pace judgement.
No continuous human playback, accessibility/comprehension or audio-sync
approval. VTT explicitly describes a silent reading track, not speech.

Final validation: **85 tests pass in 54.092 s**. Four new tests cover
VTT/cut coverage, vertical media facts and bad timestamp rejection,
no-overwrite/input guards, candidate/source/report/caption identity.
Focused four pass in 0.017 s; existing teaser/package --check and whitespace
checks pass. Earlier 81 source-frame/content regressions retained. No
notebook changed; Marimo check/export not rerun. Both full movie candidates,
full lessons/VTTs, research, old render/model helpers and dependencies/
uv.lock untouched. FFT v7 remains the first 60–90-second release milestone.

Official FFmpeg/FFprobe docs and legal page rechecked 11 November; tested
7.1.5-0+deb13u1 with GPL/libx264 enabled, external not bundled. Pillow
license page, installed pinned 12.3.0 notice and system DejaVu notice read;
FFTW accuracy notes and #1 source rechecked. No blanket commercial/codec
rights clearance, paid service, copied assets, quotes, private/operator data
or fabricated voice. Open Notebook deployment is not assumed.

Next bounded step: feedback first; otherwise assess closing reading load
and prepare one slower comparison, retaining this frozen candidate. Reading
rates alone cannot prove comprehension. No encode blocker. Full human/
tablet, independent editorial/math and rights review, audio/destination
choices, parent reconciliation and explicit exact-version publication
approval remain gates. Nothing published/merged; no account change or new
automation. Previous status/QA below remains dated historical evidence.

## 10 November 2026 · complete FFT teaser source-frame layouts

Fresh source PR #3 `c4cbdd55621cc26d7bcc6637393b5d32be882fd0`,
fetched into an isolated worktree matching the live commit. Read live main
README (template), confirmed AGENTS/ROADMAP absent there, then read #1's
instructions/roadmap and relevant source/concept registries at unchanged
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`. Read current video status,
README, FFT/teaser/keyframe data and sources, open PR inventory #1–3,
metadata and #3 discussion. No newer human review feedback identified.
Main remains c9fdf987; parent FFT #2 remains 97c8aea3, both unmerged.
Changes target existing codex/video-curves-storyboard / draft PR #3;
no unrelated work, research, notebook, root docs or account changes.

Completed prior next task: four missing question/component/assumptions/
scope layouts plus full six-scene source-frame dispatch. Added
fft_teaser_layouts.py, test_fft_teaser_layouts.py,
fft-latency/teaser-layouts.json and TEASER_LAYOUTS.md, eleven PNG previews
and report.json under fft-latency/teaser-layouts/; README and TEASER link
the handoff. Previous baseline/result renderer and preview hashes untouched.
Question does not reveal 90 ms; component shows only 20→10 and unchanged
80 ms. Four assumptions explicit. Closing retains four category titles,
one active description per 1.5-second phase and model/accuracy source roles.
Full frozen pilot, curves movie, lessons/VTTs, old model/render helpers,
dependencies and uv.lock unchanged. FFT v7 remains the first milestone.

Actual final validation: **81 tests pass in 54.577 s** after refreshing
previews and rerunning the clean process. Four new tests include all 672
1080×1920 source frames / 28 s at 24 fps, five scene cuts, four scope-phase
starts, caption identity, no early answer, four assumptions/source presence,
glyph fit, range/overflow/draft/no-overwrite and source/image/report guards.
Focused final four pass in 7.749 s; existing teaser/package --check and
git diff --check pass. No notebook changed; Marimo export not rerun.

Initial checks caught a clipped closing caption. Enlarged/lifted its band
without reducing 46-pixel caption type; moved credits higher after small-
screen inspection. Final four new full-size layouts and seven 360-wide
samples inspected, including every closing phase. No clipping found there.
Secondary source notes and synthetic disclosure remain small at 360;
the 1.5-second focuses need actual playback and device feedback. Source
report pins images/fonts/code/data and intended cues; these are not encoded
frames, measured reading/comprehension results or accessibility approval.

Rechecked official Pillow textbbox/docs and MIT-CMU license, installed
Pillow 12.3.0 license and DejaVu notice 10 November. Current stable docs
show 13.0.0; retained pinned APIs tested locally. FFTW authors' accuracy
notes rechecked as context, not timing evidence. Original graphics, no
copied assets, clips, voices, quotes, operator data or paid tools/services.

No teaser MP4/audio exists; no encoder/decode/audio-sync claim. Next bounded
step: encode first full teaser test, generate a matching silent-draft VTT,
fully decode and inspect encoded cut/focus/caption/end samples. There is
no technical source-frame blocker. Human/editorial/device and rights review,
audio choice, verified destinations, parent reconciliation and exact-version
publication approval remain gates. No publishing, merging, extra automation
or assumed Open Notebook deployment. Earlier QA below stays historical.

## 10 November 2026 · FFT vertical baseline/result still prototypes

Fresh clone of PR #3 head `99a70b7cdbbaecc94086b932fc385a532d3c12a7`,
not a stale local checkout. Live main README remains the template; AGENTS.md
and ROADMAP.md are absent on main. Read #1's contributor instructions and
roadmap at `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, relevant video
README/status, full FFT and teaser data/model/review sources, open PRs #1–3
and #3 discussion. No newer human editorial feedback identified there.
Main `c9fdf98729379dd404afce99daad1a6aa042156e` and parent FFT #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` remain unmerged/unchanged.
Remote #3 head rechecked before handoff. Work remains under videos/ on
codex/video-curves-storyboard / draft PR #3; no unrelated local work touched.

Completed previous bounded next task: original 1080×1920 baseline/result
still layouts for the proposed 28-second FFT teaser. Added
fft_vertical_keyframes.py, fft-latency/vertical-keyframes.json,
test_fft_vertical_keyframes.py, fft-latency/VERTICAL_KEYFRAMES.md,
six PNGs plus report.json under fft-latency/vertical-keyframes/; README and
TEASER now link that handoff. Numeric values and captions resolve from
unchanged lesson/model/teaser sources. One common scale: Fourier 156→78 px,
other work stays 624 px; exact 20+80=100 and 10+80=90 ms totals. Synthetic
label, large external component labels and lower caption band. Safe-region
margin is a design choice, not a certified platform-overlay template.

Actual validation: **77 tests pass in 48.561 s**, including four new tests
for true glyph bounds/safe region, source/caption/report and image identity,
common-scale geometry/color pixels, overflow refusal, draft-only guard and
output no-overwrite. Focused four pass in 0.399 s. Teaser --check, existing
curves package --check and git diff --check pass. Previous full candidates,
lesson/VTTs, existing renderers/model helpers, dependencies/uv.lock, notebooks
and research unchanged. Marimo check/export not rerun: no notebook changed.

Generated and inspected both stills at 1080, 540 and 360 widths. No clipping
found; labels/equations/captions fit and component widths compare correctly.
Synthetic disclosure remains small at 360; actual-device judgement pending.
Report records Pillow 12.3.0, all image/source/font hashes, text ink bounds,
bar coordinates and proposed cue slots. Still exports are NOT encoded frames,
full playback, caption timing, comprehension or audio-sync certification.
No teaser movie/audio exists, and the other four teaser layouts are unrendered.
FFT v7 stays the first 60–90-second release milestone, unchanged/unapproved.

Rechecked official Pillow ImageDraw/textbbox docs and MIT-CMU license page
10 November; stable docs show 13.0.0, retained pinned 12.3.0 APIs exercised
in tests and installed license read. DejaVu system font license read; no
font/library/encoder binaries bundled. FFTW authors' accuracy notes rechecked
for claim separation, not timing evidence. Original code graphics only;
no copied creator assets, narration, quotations or transcript offsets.

Next bounded step: implement remaining question/component/assumption/scope
layouts, then exercise every source frame and cue boundary before a full
teaser test render. No technical still-render blocker. Full human/tablet and
independent editorial review, four-assumption and source-card preservation,
audio choice, verified public destinations, rights, parent reconciliation and
explicit exact-version publishing approval remain gates. No upload, publishing,
merge, paid service, account change, private/operator data, new automation or
assumed Open Notebook deployment. Earlier media QA below stays historical.

## 9 November 2026 · FFT-first teaser preproduction

Fresh PR #3 source `a1ae076e794ebc5ccc3c45b65132694e3a8c0af0`;
main `c9fdf98729379dd404afce99daad1a6aa042156e`, open #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, draft parent #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` unchanged. Read live main
README, #1 AGENTS/ROADMAP (absent on main), video README/status, FFT lesson,
model/storyboard/review/identity and the known open PRs/discussions. No new
human feedback. Search again returned no rows despite confirmed open PRs;
do not treat it as an exhaustive inventory. Isolated copy matched seven
relevant current remote Git blob hashes. No unrelated changes overwritten.
Work stays under videos/ on codex/video-curves-storyboard/PR #3; the parent
FFT PR #2 and both frozen full candidates are not edited or replaced.

Completed prior next task: fft-latency/TEASER.md is one 28-second proposed
vertical storyboard for the original synthetic 100→90 ms lesson. Added
teaser.json (separate templates/timing/provenance), fft_teaser.py (stdlib
offline resolver/checker using unchanged lesson_model.py), provisional
teaser.vtt, test_fft_teaser.py and a video README link. Proposed 1080×1920,
24 fps / 672 frames IF rendered. Not a crop or timecoded excerpt. Question,
20+80 baseline, Fourier-only 20→10 change, settled 90 ms, four assumptions,
and a claim-limit/source closing card; no guessed public CTA. Sixty-two
whitespace caption words; max 2.75 words/s, provisional not measured reading
or comprehension evidence. Main 80-second v7 remains the first milestone.

Actual validation: **73 tests pass in 81.537 s**. Three new tests cover
exact 100/20/80→10/90 arithmetic and 10/9 quotient, provisional VTT equality,
source hashes, timeline/source-scene mapping, reading-budget and unrendered/
silent/draft/destination guards, storyboard/script consistency and required
assumptions/scope. Focused three tests pass (0.008 s); teaser --check,
existing curves package --check and whitespace check pass. These are script/
data regressions, NOT layout/clipping, pacing, encoded-video or audio QA.

Bound to source FFT v7 movie SHA256
1d3050b3094f1a090954cb9c2e6ed10e90d438169e86bd2cfbc2a7f13ed74036
and exact lesson hash recorded in teaser.json. No teaser movie/audio exists;
no new full-video render, frame inspection, decode, playback or synchronization
claim. Full lesson/VTT/renderer, model helper, FFT and curves movies, thumbnail,
companion/package copy, dependencies/lockfiles, notebooks and research untouched.
Old media/visual QA below is historical. Source app at inspected unmerged #1
and FFTW authors' accuracy notes rechecked 9 November; accuracy notes are
not evidence for invented timing numbers. No clip/quote/transcript offsets.

Next bounded task: incorporate feedback if any; otherwise prototype two
original vertical keyframes (baseline and settled result) with explicit
labels, synthetic flag and actual text-fit/small-view inspection. Recheck
official renderer docs/licensing before implementing that render path.
No new renderer/service/dependency selected or purchased here. No technical
storyboard blocker; rendering is not claimed unavailable. Editorial and
human/tablet review, layout/render QA, audio decision, verified destinations,
rights, parent reconciliation and explicit exact-version publication approval
remain gates. No uploads, publishing, merge, paid service, account changes,
operator/private data, extra automation or assumed Open Notebook deployment.

## 9 November 2026 · unpublished curves companion writing

Fresh PR #3 source `1358a273285983ae7a610f2b45b22839591a380e`;
main `c9fdf98729379dd404afce99daad1a6aa042156e`, open #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc` and draft parent #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` unchanged. Read live main
README, #1 AGENTS/ROADMAP (absent on main), current video README/status,
episode/storyboard/review/identity/package sources and known open PR metadata/
discussions. No new human feedback. Issue-search again returned no rows
despite the directly confirmed PRs; no claim of exhaustive PR inventory.
Isolated copy matched ten relevant current remote Git blob hashes before
edits. No unrelated work overwritten; all five changed paths are under videos/.

Completed the previous next task: same-looking-curves/SUBSTACK_DRAFT.md has
598 whitespace-delimited words of proposed public copy, separated by explicit
markers from internal editorial notes. One worked z=1+i → w=2i example,
contour-versus-field-line prediction/answer, regular-contour/zero-field caveat,
model choice, camera-depth distinction, concept links and engineering plot-
reading context. No RH/NS or shared-physics inference. Public sources and
inspiration credits are separate in role; no source assets or quotes reused.
NIST DLMF §1.9, MIT EM §4.1 and NASA CCMC Dipole.pdf rechecked 9 November.
Added companion.json for frozen candidate/lesson identity and absent public
destinations, test_curves_companion.py, and a video README link.

Actual validation: **70 tests pass in 75.948 s**. Three new tests check
candidate/lesson hashes and draft destinations, source/scope/public-copy guards,
and exact rational map/gradient identities. Focused three pass (0.002 s);
existing curves_package.py --check and whitespace check pass. These are narrow
regressions, not prose approval, model validation, reading-time evidence,
independent mathematical audit or Substack rendering certification.

Media remains legibility-v3 SHA256
f252ab6d34b79c8011c9a4bd71cb8547ceb42bd3797aa675e07e13325d65bc10.
No MP4, caption/VTT, lesson JSON, thumbnail/PNG, renderer/model helper,
package copy, dependency/lockfile, FFT, notebook or research change. No new
render, encoded-frame inspection, playback or audio-sync claim. Existing
media/thumbnail findings below remain historical. No image/embed or guessed
video/lesson URL is inserted into public copy; no Substack account accessed.

Next bounded task: address human feedback first. Otherwise return to the
first-release FFT pilot and prepare one short teaser storyboard derived from
its frozen synthetic 100→90 ms lesson, with explicit assumptions; do not
claim a rendered short without rendering and checking it. FFT v7 remains
the first release milestone, not replaced by this supporting later draft.
No technical writing blocker. Human/tablet full video review, independent
mathematical/editorial and rights review, actual Substack/mobile preview,
cover/audio choices, verified public destinations, parent reconciliation and
explicit exact-version publishing approval remain open. No publishing,
upload, merge, paid service, account change, private data, new automation or
assumed Open Notebook deployment.

## 8 November 2026 · one original curves thumbnail option

Fresh PR #3 source `63996c504f0ad17092a618954a5b00dfc12320f6`;
main `c9fdf98729379dd404afce99daad1a6aa042156e`, open pilot #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, draft parent #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` unchanged. Read live main
README, #1 AGENTS/ROADMAP (absent on main), current video README/status,
storyboard/episode/review/copy sources, known open PR metadata and #2/#3
discussions. No new human feedback. Issue-search returned no rows despite
these directly confirmed open PRs; no inference that other PRs cannot exist.
An isolated working copy matched 13 relevant fresh remote Git blob hashes
before edits. Prior work preserved; only videos/ on codex/video-curves-storyboard.

Completed prior next task: one code-drawn cover option, “Same shape? Check
the object.” Added curves_thumbnail.py, test_curves_thumbnail.py,
same-looking-curves/thumbnail.json, THUMBNAIL.md and thumbnail-previews-v2/
(1280/640/320 PNGs + hash/source/font report), with a link from video README.
Copy is separate from rendering; reuses unchanged geometry/text helpers.
Three separately labelled panels represent point images, V=1 contour and
projected source-excluded ideal dipole lines. Different plot scales,
orthographic view and conservative source-disc occlusion are documented.
No new mathematical/research claim or inference from visual resemblance.

Actual validation: **67 tests pass in 48.999 s**, including four new tests
for copy/identity/overflow, plot bounds, algebraic curve meaning/source
exclusion, export decode/dimensions/hashes/no-overwrite and committed-preview
provenance. Focused four tests pass (0.102 s); frozen publication package
--check and whitespace checks pass. Initial full suite had 66 passing tests
before the fourth provenance test; final result above supersedes it.
Inspected first full-size/320 and final full/640/320 PNGs. Corrected first
footer from categorical “not shared physics” to “definitions first” before
final previews. No clipping or panel escape found in inspected final images;
hook/panel labels readable there. Brand/footer remain small at 320; raster
inspection is not human-device/accessibility review or an audience test.

Final full-size thumbnail SHA256:
fcd38708f47bdff8d5f00a1dc3f4eb76fcc257b62b5ebfb7bd05ae1c56434388.
Bound to legibility-v3 media SHA256
f252ab6d34b79c8011c9a4bd71cb8547ceb42bd3797aa675e07e13325d65bc10.
Movie/caption timing, lesson JSON/VTT, render helpers, package copy, FFT,
research, dependencies and uv.lock unchanged. No new MP4 render, encoded-frame
audit, playback or audio-sync claim. No audio exists. Existing media QA below
remains historical, not rerun by thumbnail tests.

Retained pinned Pillow 12.3.0; official current ImageDraw/textbbox docs and
MIT-CMU license rechecked. System DejaVu Sans Bold hash in preview report;
no font/binary distribution or new license purchase. Original mathematical
plots, no creator assets, stock footage, logo, model API or operator data.
No Open Notebook deployment assumed. No upload, publishing, merge, paid
service, account change or automation.

Next bounded task: incorporate timestamped human feedback first; otherwise
prepare a short companion writing draft for this frozen episode, retaining
the explicit object definitions and no guessed public video/lesson link.
FFT v7 remains the first release milestone. No technical render blocker;
actual-device full playback, independent mathematical/editorial and rights
review, audio choice, thumbnail selection, parent reconciliation, verified
destinations and explicit exact-version publication approval remain gates.

## 7 November 2026 · frozen-candidate publication-copy draft

Fresh PR #3 source `29a2a1256105d38f809b1f6475e5266dee7b5a4e`;
main `c9fdf98729379dd404afce99daad1a6aa042156e`, open #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc` and draft parent #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` unchanged. Read live root
README, #1 AGENTS/ROADMAP (absent on main), current video README/status,
storyboard/episode/review sources and open PR metadata/discussions. No new
human feedback on #3. Isolated copy verified against 12 fresh remote Git blob
hashes before edits; existing work preserved. All changes under videos/ on
codex/video-curves-storyboard; no root, research, notebook or FFT changes.

Completed the prior next task: same-looking-curves/package.json separates
editable copy from rendering, and generated PACKAGE.md supplies proposed
title/description, primary-source links, explicitly separate inspiration
credits, concept/application links, timestamped review prompts and unchecked
release gates. Added stdlib-only curves_package.py (offline --check/--stdout),
test_curves_package.py, and links from video README and REVIEW.md. No guessed
public movie/interactive-lesson links, platform chapters or private review
locators appear in the public-copy block. NIST DLMF §1.9, MIT EM §4.1 and
NASA CCMC Dipole.pdf rechecked; roles and equation/page pointers recorded.
Sources support specified definitions/models, not visual equivalence or RH.

Validation: **63 tests pass in 81.902 s**, including three new package tests
for generated-copy equality, frozen media/lesson identity and rejection of
changed hashes/timing/title/audio/approval/destinations/source roles. Focused
three tests also pass; --check and py_compile pass. Checks are narrow drift
guards, not independent mathematical/editorial review or rights clearance.
Local current MP4 hash rechecked as
f252ab6d34b79c8011c9a4bd71cb8547ceb42bd3797aa675e07e13325d65bc10.
No media, lesson JSON, cue/VTT, renderer, dependency or lockfile changed;
no new render, encoded-frame inspection, full-playback or audio-sync claim.
The prior legibility-v3 render/sample findings below remain historical.

Next bounded task: incorporate timestamped human feedback if available;
otherwise prepare one original thumbnail option for this same frozen later
candidate, with full/small-size legibility checks and source provenance.
No technical blocker. Actual-device full playback, independent mathematical/
editorial review, audio choice, rights, parent reconciliation, verified public
destinations and exact-version publication approval remain gates. FFT v7
is still the first release milestone. No publishing, merge, paid service,
account changes, extra automation, operator data or assumed Open Notebook deployment.

## 7 November 2026 · legibility v3 and exact-version review handoff

Fresh source PR #3 `e30ea2a1c6e640c9de87aae2e833d4e47542b557`;
main `c9fdf98729379dd404afce99daad1a6aa042156e`, #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc` and parent #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` remain unchanged/open.
Read live root README, #1 AGENTS/ROADMAP (still missing on main), video
README/status/storyboard/episode sources and open PRs/discussions. No new
human feedback on #2/#3. Isolated snapshot: 29 relevant code/data/test/doc
files checked against current remote Git blob hashes. Prior work retained.

Chronological 640×360 baseline sample review: frames 0,216,408,624,816,
1008,1224,1416,1608,1752,1944. Verified baseline movie hash against its
known report. Identified undersized orientation key as the bounded visual
issue: enlarged arrows 55→90 px, axis labels 25→30 px, model labels
26→30 px; separated legend/source-exclusion and projection-note lines.
All field geometry, equations, caption text, cue times, sweep/turn intervals
and 86-second duration unchanged (cue/motion equality checked against
fresh baseline JSON). No FFT/study source, research, notebook, dependency,
lockfile or root-document changes. Only videos/ on codex/video-curves-storyboard.

Changed curves_episode.py, test_curves_episode.py and episode.json; added
REVIEW.md, review-candidate.json, episode-v2-render.json and three small
before/after PNGs. Updated current episode-render.json and video README,
EPISODE.md/status. Historical v2 QA points to its retained report; current
review identity is explicit and approval boxes remain unchecked.

Actual final validation: **60 tests pass in 46.527 s**, including two new
tests for orientation-label bounds/depth dot and review/report/source-hash
identity. All 2,064 episode source frames fit. One initial single-label
text-box height failure was corrected before render. 86.000 s/720p24/
2,064-frame H.264/yuv420p silent render fully decodes; shape/timing checks
pass. Final SHA256:
f252ab6d34b79c8011c9a4bd71cb8547ceb42bd3797aa675e07e13325d65bc10.
63 encoded samples exported; inspected final 0,408,816,1008,1224,1416,
1608,1824 at 640×360. No clipping/caption mismatch found there. Larger key
and model labels are visible in these samples; still no actual-device or
full-playback approval. Long projection formula and small secondary map
labels remain review issues. No audio/listening or audio-sync claim.
No-overwrite and whitespace checks pass. Existing owner review MP4 updated
with prior version retained; no public MP4 in Git or video-platform upload.

Retained pinned Pillow 12.3.0 and external GPL-enabled FFmpeg 6.1.1/libx264;
official ImageDraw/docs and tool licenses rechecked. No dependency purchase,
binary/font distribution, borrowed creator assets or blanket commercial-use
claim. Concept links, model assumptions, sources and limits remain in
EPISODE.md; REVIEW.md supplies timestamped feedback prompts and exact-media
checklist without marking human/editorial rights or publication approved.

Next bounded task: prepare a candidate-specific publication-package draft
(title, description, source links and review questions), checking it against
this frozen lesson; incorporate timestamped human feedback if any arrives.
No technical blocker. Human/tablet full playback, independent mathematical/
editorial review, audio choice, parent reconciliation and exact-version
publication approval remain gates. FFT v7 remains the first milestone with
unchanged gates. No YouTube/Substack/social publishing, merge, paid service,
account changes, new automation, operator data or assumed Open Notebook deployment.

## 7 November 2026 · integrated 86-second silent rough cut

Fresh PR #3 baseline `f4c40f736d1a5c8f9990a77cdf147ef1d25eccb7`;
main `c9fdf98729379dd404afce99daad1a6aa042156e`, #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc` and parent #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` unchanged/open.
Read live root README, #1 AGENTS/ROADMAP (still absent on main), current
video README/status/storyboard, source/study data and open PRs/discussions.
No new human feedback on #2/#3. In an isolated copy, 27 relevant code/data/
test/doc files were checked against current remote Git blob hashes before
work; earlier workspaces preserved. No Open Notebook deployment assumed.

Added curves_episode.py, test_curves_episode.py, episode.json/.vtt,
EPISODE.md, episode-render.json and four encoded smaller previews.
Updated video README/storyboard/status only. All paths under videos/ on
codex/video-curves-storyboard, continuing draft #3 stacked on #2.
No FFT pilot, earlier study source/MP4, research, notebook, lockfile,
dependency or root-document edits. Original 82-second spoken proposal
remains historical/unrecorded; new episode.json is this silent cut's script.

One coherent 86-second rough cut: definitions, matched map points, labelled
return to a chosen potential, 3D dipole orientation, labelled camera cut,
camera-only turn, then one recap question and answer/source card. Reuses
immutable geometry and original drawing primitives, not concatenated
study end cards. Orthographic camera rows are tested orthonormal; beta=0
recovers the earlier camera. Model assumptions/source exclusion preserved.

Actual final validation: **58 tests pass in 56.807 s** (five new tests),
including all 2,064 episode source frames fitting, geometry bounds,
cue/motion/VTT consistency, projection checks and no study-data mutation.
86.000 s/2,064 frames/720p24 H.264/yuv420p silent encode fully decodes;
ffprobe shape/timing checks pass. Final MP4 SHA256:
7a8358fc3fec937d482d4d5c5614d599698f76b4629a57f6c91baa4d35075236.
63 encoded samples exported. Inspected final 0,408,528,1008,1151,1152,
1416,1536,1823,1824,2063 at 640×360: no clipping/caption mismatch found
there. Source QA fixed panel escape/axis-label overlap; first encoded QA
fixed misleading y-only depth-loss wording during camera turn, then
rerendered/retested. Small secondary plot labels and orientation key still
need actual-tablet review. Sampled review is not full playback, pacing,
independent mathematical/editorial or accessibility approval. No audio.
Existing-output refusal and whitespace checks pass. MP4 supplied separately
for owner review, not in public Git; encoded previews/report are tracked.

Primary NIST/MIT/NASA equations and official Pillow/FFmpeg docs/licenses
rechecked. Kept Pillow 12.3.0 and external GPL-enabled FFmpeg 6.1.1/libx264;
no binaries/fonts redistributed, no new tool/purchase or blanket commercial
clearance claim. EPISODE.md records exact timeline, equations, sources,
rights, reproduction, render identity and remaining limits.

Next bounded task: chronological smaller-view review of this integrated
cut, improve the most consequential pacing/readability issue, and prepare
an exact-version editorial checklist. No technical render blocker.
Human/tablet playback, independent math/editorial review, audio choice,
parent reconciliation and exact-version publication approval remain gates.
FFT v7 remains the first milestone and its gates are unchanged. Nothing
uploaded to YouTube, posted to Substack/socials, merged, paid for, or changed
in account settings; no automation or private/operator data introduced.

## 6 November 2026 · rendered silent map/potential excerpt

Fresh source PR #3 `fe359523a6c6c65c40c6f070bd7f4e1042816293`;
main `c9fdf98729379dd404afce99daad1a6aa042156e`, pilot #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc` and parent #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` remain unchanged/open.
Read live main README, #1 AGENTS/ROADMAP, #3 video README/status,
storyboard, camera study, current sources/code and open PR state/discussions.
Main still lacks AGENTS/ROADMAP; no new human feedback on #2/#3.
Rechecked #3 head before publication; isolated snapshot, earlier work retained.

Added map_study.py, study_media.py, test_map_study.py, map-study.json/.vtt,
MAP_STUDY.md, render report and four encoded small previews. Updated only
video README/storyboard/status. All files under videos/ on existing
codex/video-curves-storyboard, continuing draft #3. FFT v7, camera study,
research conclusions, dependencies/lockfile, notebooks and root docs unchanged.

One original 32-second silent excerpt stages matching points from x=1 under
w=z², then a labelled cut returns to domain x,y for a chosen V=x²−y²
potential. Separate dashed contours and directed field lines; critical
zero-field origin marked. Different plot scales and parameter-not-time
motion disclosed. No morph equates an output grid with a force field.

Actual validation: nine-module suite **53 tests pass in 77.674 s**, including
all 768 new source frames fitting. Exact map/bounds, contour, direction,
cue/VTT and invalid-input checks; existing-output guard and whitespace pass.
720p24 H.264/yuv420p render: 32.000 s, 768 frames, silent; full decode and
media-shape checks pass. SHA256:
5dae3c75451ab655ae6996a376fe13a846e09ab95162f7af7ddde612f96286bb.
25 encoded samples exported; inspected 143,144,240,335,336,527,528,647,648,767
at 640×360, covering both sides of every caption cut. No clipping/cut mismatch
found there. Source still review caught an overlapping zero-field label,
fixed before final render. Small secondary labels still need device review;
samples do not certify full playback, unseen motion or editorial approval.
No audio exists, so no audio-sync claim. Owner review MP4 supplied separately;
public repo contains only source, report and small previews.

NIST DLMF §1.9, MIT EM §4.1 and current official tool docs/licenses rechecked.
Retained Pillow 12.3.0 and external GPL-enabled FFmpeg 6.1.1/libx264; original
graphics, external DejaVu font, no copied clips or redistributed binaries.
MAP_STUDY.md records equations, modelling assumptions, source links,
reproduction commands, source-baseline semantics and limits.

Next: retime an integrated 60–90-second cut from the two tested studies,
including 3D orientation, a single closing question/source card and larger
secondary labels. Do not blindly concatenate duplicate end cards. The old
82-second spoken script remains unrecorded; full episode not rendered.
No technical render blocker. Independent mathematical/editorial and
human/tablet review, audio decision, parent reconciliation and exact-version
publication approval remain open. FFT first-milestone gates unchanged.
No YouTube/Substack/social publishing, merge, paid service, account changes,
new automation, private data or Open Notebook deployment assumption.

## 6 November 2026 · rendered silent camera-study excerpt

Fresh source #3 `12745869662ffd0093ef7e933d428fc4b56cc519`; main
`c9fdf98729379dd404afce99daad1a6aa042156e`, pilot #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc` and parent #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` remain unchanged/open.
Read current main README, #1 AGENTS/ROADMAP, #3 video README/status,
storyboard/keyframe guide/script/model and all open PR metadata; no new
human feedback on #2/#3. Main still lacks AGENTS/ROADMAP. Fresh isolated
snapshot materializes current production files; earlier dirty work retained.

Added camera_study.py, camera_study_qa.py, test_camera_study.py,
same-looking-curves/camera-study.json/.vtt, CAMERA_STUDY.md, render/sample
reports and four small encoded previews. All changes under videos/ on
codex/video-curves-storyboard, continuing draft #3. No FFT source/MP4,
research conclusions, dependencies, lockfile, notebooks or root docs changed.

One original silent 32-second excerpt: fixed dipole curves overlap in one
view, then only the orthographic camera turns. Includes source/end card,
prediction, persistent coordinates, preprojection source mask and labeled
edge-on curve. It is not the full 82-second episode or a new release.

Actual validation: 49 tests pass in 28.866 s (all 768 source frames fit);
32.000 s/768 frames/720p24 silent H.264 render fully decodes. MP4 hash:
ee67d1b210942c1665c384655b69e16eb76c80cd727ca6e2f22a7f12e74cd5e6.
23 encoded samples exported; 11 inspected at full/smaller size, including
caption cuts, midturn, edge-on settle and source/end card. No clipping or
cut mismatch found in inspected frames; secondary formula/label small at
640. No-overwrite guard and whitespace check pass. Sample review does not
certify full playback, unseen motion, actual-device or editorial approval.

Existing Pillow/FFmpeg retained. Pillow license and NASA formulas rechecked;
FFmpeg main site timed out, so official source documentation/license and
installed encoder help/copyright used. No tool binaries/fonts redistributed,
no commercial-free blanket claim. CAMERA_STUDY.md records exact commands,
source/asset provenance, typed concept link, limits and next action.

Next: stage the map-versus-potential opening and retime the full storyboard;
improve secondary label size when integrating. No technical render blocker.
Full episode, independent mathematical/editorial review, tablet/pacing review,
audio choice and eventual exact-version publication approval remain open.
FFT v7 is unchanged and remains the first milestone; its lesson URL/review
gates are unchanged. PR #3 needs parent reconciliation. No publish/upload,
merge, account change, paid service, automation or hosting assumption.

## 5 November 2026 · two original comparison keyframes

Fresh source PR #3 `8ca5c5861ddd9423583f68006a13df26cc4da8fd`;
main `c9fdf98729379dd404afce99daad1a6aa042156e`, PR #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc` and parent PR #2
`97c8aea386535f8eca8ffd00478f36b56adc364e` remain unchanged/open.
Read current main README, pilot AGENTS/ROADMAP/source registry, video
README/status, curves storyboard/model/script/tests and all open PR metadata
and discussions. No human feedback on #2/#3. AGENTS/ROADMAP are still absent
from main and were read from unmerged #1. Isolated local snapshot fetched
the current #3 files via connector, preserving earlier dirty worktrees.

Added curves_keyframes.py, test_curves_keyframes.py, keyframes.json,
KEYFRAMES.md and four PNG previews under same-looking-curves/previews/.
Updated video README and storyboard state; no FFT lesson/renderer/MP4,
research, dependency/lockfile or repository-root changes. All work under videos/
on codex/video-curves-storyboard, continuing draft PR #3's stacked scope.

Result: mapping/potential/field comparison and two-camera dipole comparison.
Persistent coordinates, scale disclaimer, solid/dashed labels, arrows and
preprojection source-domain splitting. Conservative source-disc occlusion is
explained. Negative-φ line becomes edge-on in camera 2, explicitly labeled.
No equivalence morph, stereographic, RH, common-physics or operator-data claim.

QA: initial text-height overflow and mapped-curve panel escape were found
and fixed; final geometry has a bounds regression. Full and 640-wide stills
inspected; no final clipping/overlap found. Secondary text remains small/dense
at 640; animate/reveal sequentially, not a frozen overview teaching track.
Full seven-module video suite: 45 tests pass in 24.979 s, including four
new keyframe tests. Whitespace check passes. PNG export succeeds, with
full-size and 640-wide images decoded and inspected; no new MP4 attempted.
Pillow remains pinned 12.3.0; official current ImageDraw and MIT-CMU license
statement rechecked, plus NASA dipole components/line equation. No new
renderer, encoder, paid service, assets, fonts or licensing assumption.

Next bounded action: short silent animatic with staged reveals and enlarged
active explanations, then timing/transition QA and source/end card. No
technical rendering blocker; animation/audio/captions are not yet implemented.
Human mathematical/editorial and real-tablet review remain outstanding.
PR #3 requires parent-branch reconciliation before eventual main integration.
FFT v7 remains silent/unapproved and the first release milestone; existing
lesson URL, pacing, audio and publication gates unchanged. No upload,
publication, merge, account setting, automation or Open Notebook deployment.

## 5 November 2026 · source-checked curves storyboard, separate candidate

**State:** concrete unrecorded 82-second script and tested geometry helpers;
not rendered, reviewed or approved. FFT/latency v7 remains unchanged.

Fresh main `c9fdf98729379dd404afce99daad1a6aa042156e`, unmerged pilot PR #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, video PR #2 source
`97c8aea386535f8eca8ffd00478f36b56adc364e` inspected. Read main README,
pilot AGENTS/ROADMAP and source/concept registries, video README/status and
current REVIEW. No PR #2 discussion feedback. Fresh detached worktree keeps
prior staged/unrelated work intact. Candidate branch is
codex/video-curves-storyboard, with a draft PR targeting the existing video
branch; the small stacked diff does not modify PR #2 or main.

Added same-looking-curves/script.json (157-word unrecorded script, six timed
scenes, labels, visual directions), same-looking-curves/STORYBOARD.md (typed
concept links, coordinate/physics distinctions, equations, source ledger and
production gates), curves_models.py and test_curves.py. README links it.
All changes remain under videos/. No FFT renderer/lesson/caption/MP4,
thumbnail, Substack, notebook, dependency/lockfile or research-note changes.

The narrow lesson is to identify what a curve represents. It distinguishes
the image of x=1 under z², contours versus field lines of a chosen local
harmonic potential, and ideal 3D dipole lines under a depth-losing camera.
It includes the genuine analytic-to-harmonic relation, rather than asserting
either universal physical equivalence or no mathematical connection.
Camera projection is explicitly orthographic, not stereographic. Critical
origin, zero field direction and singular dipole source are excluded/labeled.
No RH proof, private NS claim or real operational model is used.

Actual validation:

- Five new tests pass: exact rational quadratic/gradient checks, 30 numerical
  dipole tangent samples (relative tolerance 1e-12; not a proof), two-camera
  overlap/separation, source/invalid-input guards and contiguous script budget.
- `uv run --locked python -m unittest test_video test_qa test_thumbnail
  test_small_screen test_package test_curves -v`: 41 tests pass in 46.050 s;
  five focused tests rerun successfully after final script edits.
- 157 script words across 82 provisional seconds; <=3 words/s per scene is
  only a preproduction guard, not measured speech or readable captions.
- Primary NIST DLMF §1.9, MIT EM §4.1 and NASA CCMC dipole equations/field-line
  module retrieved 5 November. Creator zeta/quaternion pages are inspiration,
  not theorem validation; no unseen transcript inferred from the sparse latter
  page. Full URLs and exact source roles are in the storyboard.
- Whitespace check passes. No new image/video render attempted; no layout,
  clipping, actual-device, human playback or audio/caption-sync claim.

Next bounded production step: two original code-drawn keyframes (mapping vs
potential; two-camera dipole comparison) with source mask, persistent axes and
plain-language legends; inspect full and smaller raster views before animating.
Remaining work is unimplemented production, not a permission/render failure.
Recheck official docs/licensing before choosing a new rendering dependency.

FFT pilot release gates remain exact-version/tablet/pacing/editorial approval,
audio decision and retiming if recorded, verified lesson URL and matching CTA.
Candidate also needs independent mathematical/editorial and eventual publication
approval. No publishing, merge, paid service, account change, new automation,
private exports/operator data or assumed Open Notebook deployment.

## 4 November 2026 · v7 package identity and claim audit

**State:** corrected draft handoffs and tested packaging; v7 video unchanged.

Fresh main `c9fdf98729379dd404afce99daad1a6aa042156e`, unmerged pilot PR #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, open video PR #2 source
`b902ecec4099e84aca458715665aeb88d55e0611` inspected. Read main README,
pilot AGENTS/ROADMAP, source/concept registries and actual FFT lesson; video
README/status, REVIEW, Substack/thumbnail handoffs, model/render/tests.
No PR #2 discussion feedback. Fresh detached worktree preserves unrelated work.

Found and corrected concrete drift: Substack editorial notes referenced v5's
old hash; REVIEW's final instruction said v6; THUMBNAIL's final v5 note was
not clearly historical. All now identify the current v7 pairing. Article body
and thumbnail pixels are unchanged. Candidate title now explicitly scopes
the gain: “2× faster FFT—but only 10 ms saved?” No engagement claim.

Added fft-latency/review-version.json (identity, title template, three credited
URLs and false approval snapshot), PACKAGE_AUDIT_V7.md (claim/evidence ledger,
source/destination distinctions and limits) and test_package.py (four narrow
guards). Updated README, REVIEW, SUBSTACK_DRAFT and THUMBNAIL handoffs.
No renderer, lesson JSON, VTT, timing, arithmetic, dependency, lockfile,
notebook, research, audio, MP4 or thumbnail-asset changes.

Actual validation:

- Current v7 MP4 rehashed; matches
  `1d3050b3094f1a090954cb9c2e6ed10e90d438169e86bd2cfbc2a7f13ed74036`.
  No new render or complete decode run; prior results remain in FOCUS_V7.
- Inspected existing encoded 75 s end/source frame and committed 320×180
  thumbnail. Credits match the three URLs in the description/article/README;
  the end-card repo path still is not a verified live exercise destination.
- FFTW accuracy notes and 3Blue1Brown Fourier page retrieved 4 November;
  roles remain implementation context and inspiration, not timing evidence.
- `uv run --locked python -m unittest test_video test_qa test_thumbnail
  test_small_screen test_package -v`: 36 tests pass in 26.571 s, including
  3,840 frame-fit checks, four new packaging guards and prior numerical tests.
  Whitespace check passes. Snapshot/strings are not OCR, semantic certification,
  URL usability tests, human review or publishing permission.

Exact blockers remain tablet/full-playback/pacing and editorial approval,
audio decision (retiming if recorded), authorized lesson deployment/verified
URL and corresponding final CTA/description/source links. All release boxes
remain unchecked; no video upload, Substack/social publication, merge, account
change, purchase, new automation or assumed Open Notebook deployment.

Next bounded work: respond to v7 review if available; otherwise prepare one
source-checked comparison storyboard for the already-proposed later candidate
“Same-looking curves, different physics,” with no private research claims.
Do not use recurring runs to infer approval or keep cosmetically retiming v7.

## 4 November 2026 · v7 focus-first visual candidate

**State:** encoded silent review candidate; no publication approval.

Fresh main `c9fdf98729379dd404afce99daad1a6aa042156e`, open/unmerged pilot
PR #1 `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, video PR #2 source
`ad0d35aced7ff2a5e33cc08f128896b0b7604e57` inspected. Read main README,
pilot AGENTS/ROADMAP and source/concept registries, video README/status,
REVIEW/storyboard, renderer/model/tests. No PR #2 discussion feedback.
Fresh detached worktree preserves prior staged/unrelated work.

Addressed SMALL_SCREEN's proposed focus-first candidate: four category titles
remain as context; only the active description appears in an enlarged panel.
Added reusable focus_cards() to render.py, updated border-pixel tests and a
new active-description-only/font-size/cue-edge test. Updated README, REVIEW,
storyboard; added FOCUS_V7.md and one encoded 640-wide comparison PNG.
No lesson JSON, VTT, arithmetic, timing, dependencies, lockfile, notebook,
thumbnail, Substack copy or research changes. Duration stays 80 seconds.

Actual validation:

- `uv run --locked python -m unittest test_video test_qa test_thumbnail
  test_small_screen -v`: 32 tests pass in 25.500 s, including 3,840 frame-fit
  checks across both fixtures and each active description at incoming/last
  outgoing frames. Whitespace check passes.
- `render.py --out out/v7-focus`, then `qa.py
  out/v7-focus/fft-latency-draft.mp4 --out out/qa-v7-focus --every-seconds 1`:
  full decode succeeds, H.264 1280×720, 24 fps, 1,920 verified timestamps,
  80.000 s, zero audio, 101 encoded samples.
- Inspected encoded 49/52/55/58 s full frames, contact sheets 09–14 and
  640-wide v6/v7 stability frames. No visible clipping in inspected samples;
  active description nominally 12→19 px at 640, but inactive titles shrink
  to 13 px. Larger current copy/fewer descriptions is observed, not proof
  of better comprehension, normal-speed readability or accessibility.
- MP4: 669,380 bytes; SHA256
  `1d3050b3094f1a090954cb9c2e6ed10e90d438169e86bd2cfbc2a7f13ed74036`.
  Existing private review-copy identity updated, older versions retained.
  Full output/QA stays ignored; one preview and provenance are in FOCUS_V7.
- Official Pillow drawing/license pages rechecked 4 November; pinned 12.3.0
  and external FFmpeg/font licensing caveats retained. No new assets/audio.

No publishing, YouTube upload, merge, account change, paid service or new
automation. Open Notebook deployment is not assumed. No private research notes,
chat logs, credentials or operator data added to the public branch.

Next bounded step: normal-speed review of v7, especially the three-second
category cues. Absent feedback, audit final packaging/source-card/description
consistency against this exact render, without default retiming or narration.
Exact release blockers remain actual-tablet/full-playback/editorial approval,
audio decision and retiming if needed, authorized lesson deployment/verified
URL and corresponding final CTA/description/source links.

## 3 November 2026 · v6 smaller-view evidence and density findings

**State:** inspectable review assets and a tested exporter; same silent v6
video, not a new render or an approved release.

Fresh main `c9fdf98729379dd404afce99daad1a6aa042156e`, unmerged pilot PR #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, open video PR #2 source
`7997d44991a32f20d9365d6d3f3ad9b99cc73bb0` inspected. Read current main
README, pilot AGENTS/ROADMAP and source/concept registries, then video
README/status/REVIEW/storyboard, renderer and QA/tests. No PR #2 discussion
feedback. Fresh detached worktree; previous staged work remains untouched.

Added `small_screen.py`, `test_small_screen.py`, `fft-latency/SMALL_SCREEN.md`
and `fft-latency/small-screen-v6/` (six PNGs and a provenance manifest).
README and REVIEW link the audit. No renderer, lesson, VTT, timing, dependency,
lockfile, thumbnail, Substack, notebook or research changes.

Actual validation:

- Rechecked existing v6 MP4 SHA256
  `2d3a2b0976951c88292229eaebbc6e6a92c4322c2714e09463055f82bead14c9`.
- Fresh `qa.py PATH_TO_V6.mp4 --out out/qa-small-screen --every-seconds 1`:
  complete decode, H.264 1280×720, 24 fps, 1,920 verified timestamps,
  80.000 seconds, zero audio, 101 decoded samples. No new video render.
- `small_screen.py out/qa-small-screen/report.json --out
  fft-latency/small-screen-v6`: six LANCZOS previews from exact encoded
  35/52/75 s samples, at 640×360 and 960×540. All six visually inspected.
- No clipping found in those samples. Main numerical equation stays distinct;
  640-wide card descriptions/source credits are nominally 12 px and the
  README pointer 11 px. Competing card/caption copy is the highest-priority
  density concern, not a measured comprehension failure. Full observations
  and a font-scale table are in SMALL_SCREEN.md.
- `uv run --locked python -m unittest test_video test_qa test_thumbnail
  test_small_screen -v`: final rerun passes 31 tests in 25.986 s, including 3,840 frame-fit
  checks and four new pack tests. Whitespace checks pass.
- Pillow resize documentation/license rechecked; pinned 12.3.0 retained.
  Manifest has hashes and relative image names, no local paths/private data.

Raster dimensions are not CSS/device measurements; stills do not establish
normal-speed readability, pacing, audio sync, accessibility or approval.
No public video upload, publication, merge, paid service, account change,
new automation or assumed Open Notebook deployment.

Next bounded increment, absent feedback: prototype a focus-first four-card
candidate with only the active description enlarged, retaining all four
category titles and existing cue semantics; compare encoded 640-wide frames
and timing against v6 before promoting it. Actual-tablet/full-playback and
editorial approval remain pending. Other exact blockers: audio-format decision,
retiming if human narration chosen, authorized lesson deployment/verified URL
and corresponding final CTA/description/source links.

## 3 November 2026 · v6 removes decorative moving totals

**State:** newly rendered silent review draft, not a finished approved video.

Fresh main `c9fdf98729379dd404afce99daad1a6aa042156e`, unmerged pilot PR #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, open video PR #2 source
`049c08ab42bc585ab0fb56b09c2ea5a89629e30c` inspected. Read main/pilot
README, pilot AGENTS/ROADMAP and source/concept registries, then video status,
README, REVIEW, storyboard, audit, lesson/model/renderer and relevant tests.
No PR #2 discussion feedback. A fresh detached worktree preserves earlier
staged work; only videos/ changes are added to the dedicated video branch.

Addressed AUDIT_V5 Finding A, without changing caption cues, scene duration,
example arithmetic, numerical assumptions, source registry or research claims.
Both moving bars now use model-derived endpoint arrows instead of showing
precise-looking easing totals: →90 ms during 18–21 s, →80 ms during 40–43 s.
The first beat is explicitly labelled “TRANSITION · Fourier time ÷ 2” (the
alternate fixture correctly uses ÷4). Exact totals are restored only once
the bars settle. The 43 s limit hold and 44.5 s formula reveal are unchanged.
Data owns the text/timing; bar() accepts an optional total-label override.
Both transition durations are validated to finish within their first cue.

Changed render.py, lesson_model.py, lesson.json, test_video.py, README,
REVIEW, storyboard and a dated note on the historical AUDIT_V5, plus this log.
No dependency, lockfile, audio, font, notebook, thumbnail or Substack changes.

Actual validation on final inputs:

- `uv run --locked python -m unittest test_video test_qa test_thumbnail -v`:
  27 tests pass in 31.691 s, including all 3,840 frame text-fit checks across
  both scenarios, new transition/endpoint text and boundary assertions,
  invalid halve-timing guards, existing ceiling-hold/reveal pixel checks,
  canonical VTT/transcript freshness and encoded QA fixture tests.
- Final render: `uv run --locked python render.py --out out/v6-final`.
- Encoded check: `uv run --locked python qa.py
  out/v6-final/fft-latency-draft.mp4 --out out/qa-v6-final --every-seconds 1`
  (one line). Complete decode succeeds; H.264, 1280x720, 24 fps, 1,920 frames,
  all timestamps verified, 80.000 s, zero audio streams. 101 samples exported.
- Inspected encoded contact sheets 04,05,09,10 covering changed beats and
  cuts; full-size 19 s and 42 s frames inspected for arrow/transition label
  legibility. The 90/80 ms settled labels and 44.5 s formula remain legible
  with no clipping in these samples. This is targeted sampled QA, not full
  playback, an actual-tablet test or comprehension/accessibility approval.
- Final output: 668,634 bytes, SHA256
  `2d3a2b0976951c88292229eaebbc6e6a92c4322c2714e09463055f82bead14c9`.
  An earlier unreviewed local v6 render used a longer transition label; it
  was superseded before delivery. Only the v6-final hash identifies this draft.
- Existing private review-copy identity replaced, retaining previous versions;
  no public video upload. Generated MP4/QA evidence stays ignored in git.
- Official Pillow drawing/license and FFmpeg legal pages rechecked 3 November
  2026. Existing pinned Pillow 12.3.0 retained (current docs are 13.0.0);
  external encoder/font and build-dependent licensing caveats unchanged.

Whitespace validation passes. This does not approve a title/thumbnail/video
combination or clear the learner-link blocker. No publishing, merging, account
changes, paid service, new automation or assumed Open Notebook deployment.

Next bounded increment, if no editorial feedback: inspect v6 at tablet-sized
viewports for the dense formula/four-card/source scenes and record specific
readability findings before proposing any unrelated retiming. Actual-device
normal-speed review still belongs to Karin; scaled stills cannot replace it.
Remaining release gates: full/tablet/editorial review and exact-version
approval, audio-format decision and retiming if narration chosen, authorized
lesson deployment/verified URL and matching final CTA/description/source links.

## 2 November 2026 · chronological v5 encoded-sample audit

**State:** concrete timestamped audit and denser QA coverage, not full human
playback, an updated video or release approval.

Fresh main `c9fdf98729379dd404afce99daad1a6aa042156e`, open pilot PR #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, video PR #2 source
`2fdc751d517e79451b774634107d6366a95c0187` inspected. Read main and pilot
README, pilot AGENTS/ROADMAP (absent on main/video), source/concept registries;
video README/status/REVIEW/storyboard/captions/model/renderer and QA/tests.
PR #2 discussion timeline has no feedback. Used a fresh detached worktree;
older staged checkouts and all non-video work remain untouched.

Added optional `qa.py --every-seconds N` (positive whole seconds). It retains
the existing 39 cue/scene/edge samples and adds regular chronological frames.
Omission preserves existing behavior. Selection is validated before creating
an output directory; report records the interval. Updated `test_qa.py` and
README; new `fft-latency/AUDIT_V5.md` contains timestamped findings and limits.
No lesson, renderer, caption, thumbnail, Substack or research changes.

Actual validation:

- Complete decode of the matching existing silent v5 MP4 succeeds. Input
  SHA256 `d2a0365545602c55af3ee6018944045a5804a125b0dd5af80d7585c85efe12d4`;
  H.264, 1280x720, 24 fps, 1,920 timestamps verified, 80.000 seconds, no audio.
- Ran `uv run --locked python qa.py PATH_TO_MATCHING_V5.mp4 --out
  out/audit-v5 --every-seconds 1` (one line). 101 frames, 17 contact sheets;
  inspected all sheets in chronological order and full-resolution 19 s,
  35 s and 49 s samples. New QA source SHA256 in the generated report:
  `45ae6c25baf9f54564c8cf4cf95ee2e8590ed988fc5e732e9cf96fc21094d9b9`.
- `uv run --locked python -m unittest test_video test_qa test_thumbnail -v`:
  25 tests pass in 25.144 s, including all 3,840 rendered-frame fit checks,
  encoded fixture/report checks and the new regular-sampling test. The latter
  checks default 39 coverage, whole seconds, preserved cuts, sorted unique
  selection, final frame and invalid intervals. No dependency/lock change.
- Whitespace check passes. Official FFmpeg select and license/build pages
  rechecked 2 November 2026; existing external build/font caveats retained.

Finding A (editorial clarity, not wrong endpoint math): 18–21 s and 40–43 s
show precise-looking intermediate totals produced by easing (e.g. 97.41 ms
at 19 s). They are not measured timing results and add unnecessary reading
load. Recommend transition/endpoint cues during motion, exact endpoint labels
once settled, while preserving the 43 s hold and 44.5 s ceiling-formula reveal.
The complete timestamp table distinguishes sampled checks from human pacing
questions. No sampled clipping/missing scene/wrong final value was found.
No full normal-speed/tablet review, all-frame visual check, audio listening,
comprehension or publication approval is claimed. Do not clear those gates.

Render status: video unchanged; no new MP4 render or review-copy replacement.
Generated QA evidence stays ignored under out/ and can be reproduced; no new
public binary assets. No publishing, merging, account changes, purchases,
automation creation or assumed Open Notebook deployment. Existing source-path
CTA is still not a verified live learner URL; PR #1 remains unmerged.

Next bounded increment: address Finding A in the two animation beats with
targeted boundary tests, render a new draft and inspect its encoded result.
Do not change unrelated scenes or mark release approved. Remaining blockers:
Karin's full/tablet/editorial review and exact-version approval; audio decision
and retiming if narration; authorized lesson deployment/verified URL and matching
final CTA/description. This audit is not evidence those conditions are met.

## 2 November 2026 · original prediction-first thumbnail candidate

**State:** reviewable video packaging, not an approved thumbnail or release.

Fresh remote main `c9fdf98729379dd404afce99daad1a6aa042156e`, open pilot PR #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, and open video PR #2 source
`88a935885bc1492c472239b4817b867a1568f9e2` inspected before this increment.
Main/video have no AGENTS or ROADMAP; read both from current pilot PR #1,
along with its README, source/concept registries and complete lesson notebook.
Read video README, status, review, lesson/model/renderer and relevant tests.
PR #2 has no comments/reviews in the retrieved discussion timeline. A fresh
detached worktree avoids the older checkout's staged changes; those are untouched.
All changes remain under `videos/` on the dedicated video branch/PR.

Added `thumbnail.py`, `test_thumbnail.py`, `fft-latency/thumbnail.json`,
`fft-latency/THUMBNAIL.md` and two small PNGs under
`fft-latency/thumbnail-candidate/`; README and REVIEW link the candidate.
The hook asks “2× faster FFT. 2× faster system?” rather than asserts a total
gain. The canonical model drives the proportional baseline 20/80 ms bar and
text, including alternate-scenario checks. Original code-drawn graphics only,
with explicit synthetic/draft labels, question mark, text alongside color,
alt text and a bottom-right overlay reserve. No answer reveal in the thumbnail.
No screenshots, third-party visual assets, private data, audio or generated voice.

Actual validation:

- `uv run --locked python -m unittest test_video test_qa test_thumbnail -v`:
  24 tests pass in 49.995 s, including all 3,840 frame text-fit checks,
  VTT/transcript, encoded-fixture QA and four new thumbnail tests.
- New tests check model values, proportional boundary pixels, actually drawn
  hook/qualifier/draft text, alternate 200 ms/100 ms/4× rendering, decoded PNG
  sizes/mode/file size and refusal to overwrite existing output folders.
- Exported with `uv run --locked python thumbnail.py --out
  fft-latency/thumbnail-candidate` (one line), then inspected both 1280×720
  and 320×180 images for text clipping, question mark, labels and balance.
  This is desktop visual inspection, not actual-tablet testing or CTR evidence.
- Full PNG: 43,371 bytes, SHA256
  `ea7f5e46f2d6f188ed1fb651c38d99d2e6a3d5160de9f7d93f3d5bdb929cf58d`.
  Small preview: 24,269 bytes, SHA256
  `3c829f164872cb3321e02c0a5c71387b57b731b5e1d3df9d7fe5965d02252578`.
- Whitespace check passes. Official Pillow drawing/license docs and YouTube
  thumbnail help rechecked on 2 November 2026; links and provenance in
  THUMBNAIL.md. Locked Pillow 12.3.0 retained; current docs are 13.0.0.
  No dependency, lockfile, font binary or renderer-tool choice change.

Render status: existing 80-second silent v5 MP4 unchanged, no new video render
or review-copy replacement. Captions, lesson arithmetic, Substack article,
research conclusions, source registry and Marimo pilot are unchanged. No new
automation, purchase, public video/social/blog posting, merge, account change
or assumed Open Notebook deployment. The committed PNGs are draft PR assets,
not a YouTube upload. Publication approval remains absent.

Next bounded increment if no feedback: audit the complete silent v5 playback
in chronological segments, record timestamped issues rather than another
packaging draft, and fix only any specific pacing/continuity defect found.
Remaining release blockers: Karin's full/tablet/editorial review and exact-
revision approval; audio-format decision (and retiming if narration chosen);
authorized lesson deployment/verified learner URL and final matching links.
The target dates in unmerged PR #1 are not evidence that these gates passed.

## 1 November 2026 · Substack companion draft for the pilot

**State:** reviewable supporting copy, not a published post or video approval.

Fresh remote main `c9fdf98729379dd404afce99daad1a6aa042156e`; open pilot
PR #1 `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`; draft video PR #2
source `d911032ab6edccde549cb07a4c5a7202d0c94594` before this increment.
Read current README/main and pilot, AGENTS/ROADMAP, source/concept registries,
pilot notebook and video README/status/REVIEW/model/tests. No PR #2 feedback.
Local editable inputs matched remote Git blob hashes. Work remains under
`videos/` on the existing dedicated branch.

Added `fft-latency/SUBSTACK_DRAFT.md` with reader-facing copy separated from
editorial notes: a prediction, worked before/after table, percent-versus-ratio
distinction, ideal ceiling, explicit assumptions, the four claim categories,
concept placement and sources. Video and lesson URLs remain placeholders.
The slider prompt explicitly compares hypothetical workloads rather than
prescribing extra computation. No operational data or research claims.
README links the draft; two regression tests check its numerical block against
the canonical timing model and retain draft labels/unresolved links/gates.

Verification: 20 tests pass in 43.128 seconds, including all 3,840 frame checks,
VTT/transcript, encoded-fixture QA and both new draft checks. After one wording
clarification outside the checked block, both draft tests were rerun and pass.
Complete Markdown was manually inspected for calculation, claim scope, links,
table/heading structure and separation of editorial material. Whitespace check
passes. Substack rendering and actual-tablet preview are not claimed tested.
FFTW's primary accuracy notes and the original 3Blue1Brown Fourier lesson were
retrieved on 1 November 2026; no quoted prose or third-party assets reused.

Render status: existing silent v5 unchanged; no new render or review-copy upload.
SHA256 rechecked:
`d2a0365545602c55af3ee6018944045a5804a125b0dd5af80d7585c85efe12d4`.
No renderer, lesson, notebook, dependency, lockfile, audio or source registry
changed. Open Notebook deployment remains unassumed. No purchase, publishing,
merge, account setting change or new automation.

Next bounded video-packaging increment, absent editorial feedback: prepare an
original code-generated thumbnail candidate based on this same synthetic
pipeline, with a readable prediction hook and no new performance claims.
Release still needs Karin's full video/tablet/editorial review, audio decision,
authorized lesson deployment/verified URL, matching final links and explicit
approval for the exact video and article revisions. Do not publish the draft.

## 1 November 2026 · v5 ceiling transition clarified

**State:** updated rendered review draft, not a publication-approved video.

Fresh main `c9fdf98729379dd404afce99daad1a6aa042156e`; open pilot PR #1
`7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`; draft video PR #2 source
baseline `da902ae170f1e39813b8e39c6d273d414289f3c5` before this increment.
Read remote main/pilot README, AGENTS/ROADMAP, source/concept registries;
video status/render/model/data, then current handoff/storyboard/README/tests.
Editable local inputs matched remote Git blob hashes; no PR #2 feedback.
All changes remain on `codex/video-fft-latency`, under `videos/` only.

Changed renderer, lesson data/model, tests, README, storyboard, REVIEW and
this log. No dependency, canonical caption/VTT, duration, example arithmetic,
source registry, notebook or research conclusion changed. The ceiling scene
now labels its 40–43 s moving bar as a transition, holds the final 80 ms value
from 43 s, and reveals the 1.25x formula with its cue at 44.5 s. Text/timing
configuration lives in lesson data; a guard requires the transition to end
before the second cue. The alternate fixture likewise ends at 100 ms/2.00x.

Validation actually completed:

- Full locked suite: 18 tests pass in 23.417 seconds, including all 3,840
  frame text-fit checks across both synthetic scenarios and new transition/
  hold/reveal boundary, amber-only limit bar and invalid-timing checks.
- After editorial documentation updates, both transcript/gate tests pass
  again. Canonical VTT is unchanged. Staged whitespace checks pass.
- Full original render: `uv run --locked python render.py --out out/v5`.
- Encoded QA: `uv run --locked python qa.py out/v5/fft-latency-draft.mp4
  --out out/qa-v5` (one line). Complete decode succeeds; H.264, 1280x720,
  24 fps, 1,920 frames, 80.000 s, zero audio streams; all frame timestamps
  verified. QA exported 39 samples/seven contact sheets. No alternate full
  video is claimed; that scenario is covered by rendered-frame tests.
- Inspected encoded contact sheet 04 (40 s cut, 44.5 s cue reveal, 49 s cut)
  and an additional full-size frame at exactly 43 s. Labels, 80 ms hold and
  equation are readable with no visible clipping in those samples. This is
  sampled QA, not full human playback or an actual-tablet usability review.
- New MP4: 701,569 bytes; SHA256
  `d2a0365545602c55af3ee6018944045a5804a125b0dd5af80d7585c85efe12d4`.
- Existing review-copy identity is used for replacement, preserving earlier
  versions. No new public upload or publishing approval is implied.
- Pillow drawing documentation and FFmpeg's official legal page were checked
  on 1 November 2026. Existing pinned Pillow 12.3.0 remains; no upgrade to
  the newer documentation version or renderer/license change is implied.
  GPL-enabled system encoder stays external; no font/binary redistribution.

Next bounded supporting-content increment, absent review feedback: draft a
short Substack companion for this same pilot with one prediction, the worked
100->90 ms calculation and a learning-link placeholder, not another topic.
Do not post it. Human pacing/tablet review, silent-versus-human-narration
choice, authorized lesson deployment/verified URL, final CTA and exact-version
publication approval remain release gates. Open Notebook is not assumed
deployed. No merges, settings changes, paid service, telemetry, private notes,
public posts or new automation were included.

## 31 October 2026 · reproducible encoded-video QA

**State:** tested local QA increment; existing silent v4 MP4 unchanged.

Fresh remote main `c9fdf98729379dd404afce99daad1a6aa042156e`; open pilot
PR #1 `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`; draft video PR #2
`e066989c54c789836a7ff377eed4725d8b21cf2f` before this increment. Read
current main/pilot README, AGENTS/ROADMAP, source/concept registries and video
README/status/render/model/storyboard. No PR #2 comments. Local editable
inputs matched remote Git blob hashes. Changes remain only under `videos/`.

Added `qa.py` and `test_qa.py`; updated README commands/limitations and this
log. No lesson, renderer, caption, math conclusion, dependency or audio change.
QA reads a local encoded file, verifies dimensions/duration/frame count/rate
and each presentation timestamp, then fully decodes it with error-stop enabled.
Samples both sides of caption cuts plus scene midpoints and first/last frames;
exports full-resolution PNGs, labelled contact sheets and JSON provenance.
The report includes file/tool/lesson hashes and encoder/prober versions, not
private paths or arbitrary source metadata. It never grants release approval.
Unexpected audio requires a separate sync review. Existing packs are protected
from overwrite; incomplete packs after failure are not successful reports.

Validation: complete suite `uv run --locked python -m unittest test_video
test_qa -v` passed all 16 tests in 38.590 seconds, including all 3,840 existing
layout frames and four new QA tests. New coverage includes cue-cut selection,
wrong geometry/rate/count/timestamps/duration/audio rejection, a real local
synthetic H.264 fixture, report/sample output and no-overwrite behavior.
After adding tool-version metadata, the four QA tests were rerun successfully.
No notebook was modified; its check/export is not newly claimed here.

Actual command on the unchanged v4 MP4:
`uv run --locked python qa.py out/v4/fft-latency-draft.mp4 --out
out/qa-v4-20261031-final` (one line). Result: 39 samples, seven sheets;
H.264, 1280x720, 24 fps, 1,920 frames, 80.000 s, zero audio streams;
all presentation timestamps verified and complete decode succeeded.
Input SHA256 remains
`2035c73833e041e6eee7317705139660cfdc2c68c11907c435b4d14ec39abd37`.
Outputs stay in ignored `out/`; no new MP4 render or review-copy upload.
Inspected contact sheets 04, 06 and 07 covering formula/ceiling, question/
readiness cuts and end-card transitions; no visible clipping in those samples.
Full-resolution frames remain available for closer reading. This is sampled
QA, not full human playback or actual-tablet accessibility certification.

Official FFprobe/filter pages initially timed out; their official indexed
documentation and upstream FFmpeg source documentation were retrieved for
the frame/JSON/select options. Existing FFmpeg/Pillow license caveats remain;
no packaged binaries, external assets, paid services or new dependencies.

Next bounded editorial/code increment: clarify the ceiling transition's
moving total versus final limit. At 40.000 s the bar still shows 90 ms while
the 1.25x ideal-limit formula is already present; it reaches 80 ms by 43 s.
This is a review point, not wrong final arithmetic. Consider distinct labels
or delaying the final formula until the animation finishes, with a boundary
regression test and encoded-frame review. Do not change the final 80 ms limit.
The report's expected caption metadata is not OCR or proof that a supplied
video matches a lesson; inspect pixels and verify the intended input hash.
Release blockers remain human/tablet review, audio decision, an authorized
lesson deployment/verified URL, final CTA and exact-version publication
approval. Open Notebook deployment is not assumed. No merge, publishing,
settings change, workflow rerun, private data or research claims included.

## 31 October 2026 · live-lesson release-dependency audit

**State:** concrete deployment blocker identified; silent v4 remains unapproved.

Fresh source: main `c9fdf98729379dd404afce99daad1a6aa042156e`, open pilot
PR #1 `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, draft video PR #2
`c15591adcaa07b97467afbec10e862e9bb76fc21`. Read remote main/pilot README,
pilot AGENTS/ROADMAP, source/concept registries, notebook and deployment
workflow; current video README/status/review, lesson data and renderer.
No PR #2 feedback. Editable local files matched the remote Git blob hashes.

Read-only public Actions history returned five runs. Pilot content tests
succeeded at its current head (run 40734730180), but the sole Pages run
40723050432 failed on 28 October at main's original template commit.
Its build/export and artifact upload succeeded; deploy failed with HTTP 404.
The failure annotation advises checking whether Pages is enabled. Public
Pages metadata also returned 404; authenticated settings were not inspected.
This identifies a deployment gate, not a definitive settings diagnosis or an
FFT/render failure. No successful Pages run or actual lesson URL was found.
The main build did not include the unmerged FFT lesson. Official GitHub Pages
custom-workflow docs were checked; no setting, workflow or deployment changed.

Added `fft-latency/LESSON_LINK.md`: dated evidence table, current end-card
inventory, ordered approval-dependent handoff and pending verification fields.
Linked from README and REVIEW. Added an offline regression test checking the
actual drawn draft end-card pointer and the handoff's pending status. The
description placeholder stays intact; no guessed Pages address or Open
Notebook deployment is substituted. All changes remain under `videos/`.

Render status: unchanged v4, no rerender or new playback approval claimed.
Validation: all 12 locked-environment unittest tests pass in 45.828 seconds,
including all 3,840 frame text-fit checks across both synthetic scenarios,
canonical VTT/transcript checks and the new drawn end-card/handoff test.
Complete handoff Markdown inspected; staged whitespace check is clean.
SHA256 rechecked:
`2035c73833e041e6eee7317705139660cfdc2c68c11907c435b4d14ec39abd37`.
The existing review MP4 is unchanged; no replacement upload is needed.

Next bounded code increment, absent editorial feedback: a reusable local QA
command to extract encoded scene/caption-boundary contact sheets and media
facts, making future human reviews reproducible without publishing anything.
Release still needs an authorized PR #1 merge/publishing-source decision,
successful deployment containing the lesson, actual tablet interaction check,
matching final CTA/description, audio decision and exact-version publication
approval. These release gates do not block continued local QA work.
No merge, settings change, workflow rerun, paid service, public upload, private
data or research conclusion was included. No new automation was created.

## 30 October 2026 · editorial handoff for v4

**State:** review materials ready; video remains the same unapproved silent v4.

Fresh retrieval: main `c9fdf98729379dd404afce99daad1a6aa042156e`, open
pilot PR #1 `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`, video PR #2
`448987cc64d01e6162614eedfc831b9c3172e981`. Read current main/pilot README,
AGENTS, ROADMAP, source/concept registries; current video README/status,
lesson data, storyboard and VTT. No new video PR comments. Relevant local
handoff inputs matched the freshly inspected remote source before edits.

Added `fft-latency/REVIEW.md`: tablet-readable exact caption transcript,
eight-shot review table, assumptions and arithmetic, draft title/description,
source/credit links, feedback template and deliberately unchecked release gates.
Linked it from `videos/README.md`. Added two regression tests to `test_video.py`
for transcript/timing freshness and draft/gate preservation. No renderer,
lesson, numerical model, dependency or audio was changed.

Validation: 11 tests pass in 55.787 seconds, including all 3,840 frame checks
across the two existing scenarios. After removing Markdown hard-break trailing
spaces, the two handoff-specific tests were rerun and pass. Manually inspected
the complete Markdown handoff for script, timing, arithmetic and draft labels.
FFTW's primary accuracy notes and the original 3Blue1Brown Fourier lesson
were retrieved on 30 October 2026 for source/credit verification. No quotes,
third-party footage, music or voices are used. No research conclusions added.

Render status: no new render needed or claimed; this handoff describes v4,
80.000 seconds, silent, SHA256
`2035c73833e041e6eee7317705139660cfdc2c68c11907c435b4d14ec39abd37`.
The existing review MP4 is not republished or replaced for a documentation change.
No full human playback or actual-tablet accessibility review is marked complete.

Next bounded step: perform a read-only publication-readiness check of the
pilot's Pages/Actions state and the end-card call-to-action; if not live, keep
the explicit placeholder and record the exact missing gate. Do not enable
Pages or alter settings without approval. Incorporate any Karin feedback
before producing another cosmetic render. Full review, audio choice, live
lesson URL and explicit publication approval remain release blockers, not
technical-render blockers. No merge, public upload, purchase, account change
or new automation performed. Other agents' files remain untouched.

## 30 October 2026 · FFT/latency visual draft v4

**State:** reusable-model/code increment with rerendered original review pilot;
not a new episode or approved public release.

### Retrieved state and files

Fresh main `c9fdf98729379dd404afce99daad1a6aa042156e`; open pilot PR #1
at `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`; video PR #2 at
`0aaa36497a78ccdd03306dada72c324f9507e04d` before this increment. Read
remote main/pilot README, AGENTS, ROADMAP, sources, concept links and pilot
notebook; then video README/status/render/tests/data. No new PR #2 comments.
Local editable video sources matched the remote head before edits.
All modifications remain under `videos/` on `codex/video-fft-latency`.

Added `lesson_model.py` and `fft-latency/scenarios/half-share.json`; changed
lesson templates, renderer, tests, generated VTT, README and this log.
Numeric captions/labels now share exact rational calculations; bar lengths
scale against the baseline, rather than a fixed 100 ms assumption.
Added input/precision guards and exact-versus-rounded quotient notation.
The public pilot stays 100 → 90 ms; alternate 200 → 125 ms is only a reuse test.

### Verification

- Initial new text-capture test sampled the second result cue rather than its
  sum cue, so its expectation failed. Corrected test sample to 28 s; no
  production change was needed for that failure.
- Final locked run from `videos/`: 9 tests pass in 23.461 seconds,
  including arithmetic/text assertions and bar-color pixel
  checks for the alternate scenario; VTT freshness; cue/focus synchronization;
  invalid/rounded-input guards; all 3,840 frames across both scenarios fit.
- A verification invocation from the repo root failed to import `test_video`;
  rerunning from the documented `videos/` directory passed. No dependency fix
  or project-wide environment change was needed. Whitespace checks pass.
- Full original pilot render `out/v4/fft-latency-draft.mp4`: H.264, 720p,
  24 fps, 1,920 frames, 80.000 s, 694,441 bytes, deliberately no audio.
- Full encoded-file decode succeeds; extracted original result frame at 28 s.
  Original formula and alternate formula/bar/ceiling stills inspected, with
  correct 125 ms / 1.60× / 2.00× alternate results and no visible clipping.
- Alternate CLI still export succeeds; no alternate full MP4 is claimed.
- Original MP4 SHA256:
  `2035c73833e041e6eee7317705139660cfdc2c68c11907c435b4d14ec39abd37`.
- Python's official Fraction docs and FFmpeg legal page checked on 30 October
  2026. Existing Python/Pillow/FFmpeg tool choice and dependency lock retained;
  no paid service, new package, downloaded asset or redistributed binary.
- No notebook, source registry, research conclusion, public upload or merge
  changed. Open Notebook deployment and Pages availability remain unverified.

### Next bounded step / exact remaining gates

Before adding another topic, prepare an editorial handoff for this pilot:
plain script, shot-level review checklist and draft description/source links,
all explicitly marked for Karin's approval. These can be reviewed on a tablet
without running the renderer. Publication still needs full human/tablet playback,
audio-format decision and verified live Marimo link. No technical render blocker.

## 29 October 2026 · FFT/latency visual draft v3

**State:** updated rendered review draft; no publication approval claimed.

### Retrieved state

- Fresh main remains `c9fdf98729379dd404afce99daad1a6aa042156e`.
- Open PR #1 remains at `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc`;
  video PR #2 at `e1aba4305ab5cc7e031b1e47e870db80f757dbfc` before this increment.
- Read current remote README, pilot AGENTS/ROADMAP/source and concept registries,
  video README/status/render/data/tests. PR #2 has no review comments.
- Editable local source files matched the inspected remote head before edits.
  Continuing the same dedicated branch; no changes outside `videos/`.

### Bounded changes

- Opening now asks the question instead of displaying a not-equal answer during
  the prediction pause. The mathematical conclusion is unchanged.
- Four distinct 3-second captions now each have one outlined, labelled focus
  card. Card content moved into lesson data; muted cards remain legible.
- Added shared `cue_at()` timing for captions and attention cues, pixel-level
  focus tests at incoming/outgoing boundaries and VTT freshness regression test.
- Updated lesson JSON, renderer, tests, regenerated VTT, storyboard, README and
  this status log. No new external assets/dependencies or narration.

### Validation actually completed

- Same pinned Pillow 12.3.0/uv lock; 6 unittest tests pass in 12.759 seconds,
  including all 1,920 frame text-fit checks and caption reading-rate guard.
- Full render: `uv run --locked python render.py --out out/v3` succeeds.
- FFprobe: H.264, 1280×720, 24 fps, 1,920 frames, 80.000 seconds,
  672,514 bytes, deliberately no audio.
- Full encoded video decodes without reported errors. Inspected opening and
  card stills plus four encoded samples from 49–61 seconds: focus progresses
  complexity, stability, latency, readiness with its matching caption; no
  visible clipping. These are sampled checks, not full human playback review.
- New MP4 SHA256:
  `478ac6d896bb557dad694c1cd1e8ff4de90d76fc10e3c080fbb937a96b40cebd`.
- Output remains ignored, not committed. Updating the existing review-copy
  identity preserves the prior version. Nothing uploaded to a public platform.
- Pillow drawing/docs/license rechecked; no renderer change or paid service.
  The FFmpeg legal page timed out on recheck; the prior build/license caveat in
  README remains unchanged. No binaries/fonts are redistributed.
- No notebook modified; pilot/tablet/Pages validation is not reclassified as
  complete. No research material or conclusions changed.

### Next action and blockers

Next code increment, if editorial feedback is not yet available: remove the
remaining hard-coded numerical labels/scales and add a second synthetic
parameter set to test reuse without caption/graphics contradictions.
Release still requires full human/tablet playback review, the silent-versus-
authorized-human-narration decision, a verified live lesson link and publication
approval. Technical rendering is not blocked. PR #1 is still unmerged.

## 29 October 2026 · FFT/latency visual draft v2

**State:** rendered technical preview, not editorially approved or published.

### Retrieved state and provenance

- Fresh remote `main`: `c9fdf98729379dd404afce99daad1a6aa042156e`.
- Only open PR at retrieval: #1, head
  `7905dc2b30ad9c05436f4db4a03d9cfe34224ffc` (unmerged).
- Read main README and PR-head README, AGENTS, ROADMAP, source/concept registries
  and `apps/fft_and_latency.py`. No prior video status/branch existed.
- Dedicated branch `codex/video-fft-latency` starts from main; all changes
  confined to `videos/`. PR #1 and research conclusions are untouched.
- No Open Notebook deployment assumed. No private notes, telemetry or credentials.

### Delivered files

Python renderer/reusable components; lesson/scene data; script in caption data;
storyboard; WebVTT captions; README with commands, provenance and license notes;
exact Pillow dependency + uv lock; tests; this log.
Generated MP4 and eight review stills live in ignored `videos/out/v2/` locally,
not as binary files in the source PR. A review copy is delivered separately.

### Validation actually completed

- `uv lock`, `uv sync --locked`: successful. Pillow 12.3.0, Python 3.12.14.
- `uv run --locked python -m unittest test_video -v`: 4 tests pass (22.817 s).
  Includes 1,920 frame render/text-fit checks, arithmetic, scene/caption coverage,
  <=21 caption characters/second and boundary/glyph smoke checks.
- First test caught overflowing intermediate decimal labels; display rounding
  repaired. Visual inspection caught exact-equals on a rounded quotient; changed
  to approximation sign, separated variable definitions and rerendered v2.
- `uv run --locked python render.py --out out/v2`: successful.
- FFprobe: H.264, 1280×720, 24 fps, 1,920 frames, 80.000 s, 650,856 bytes,
  no audio stream (deliberate).
- Full encoded-file FFmpeg decode to null: successful, no reported errors.
- Inspected all eight scene midpoint stills (across v1/v2) and v2 encoded frame
  at 35 s: text/notation/bars readable, no visible clipping. This is sampled
  visual QA, not a complete human playback review or accessibility certification.
- MP4 SHA256:
  `222507bf0c654a8d120688a9580ef5f8fdeea3a64182cd61e34224609f906646`.
- Captions burned in from canonical cue data; separate VTT from the same data.
  No speech exists, so audio synchronization is not yet applicable.
- `git diff --check`: clean. No Marimo notebook modified; notebook integration
  still depends on unmerged PR #1 and unverified Pages/tablet checks.

### Next bounded increment / exact remaining gates

1. Review complete playback and scene transitions at tablet size; improve pace
   and the four-question card if comprehension needs more breathing room.
2. Karin chooses silent version or an authorized human narration; record and
   retime captions if narration is chosen. No fabricated/cloned voice.
3. Replace repository-path call to action with a verified published Marimo URL
   once the separate pilot clears its gates.

No technical render blocker remains. Outstanding release gates: human editorial/
mathematical review, real tablet usability, final audio decision, verified lesson
link and explicit publication approval. No uploads, merges, paid services,
account changes or new automations performed.
