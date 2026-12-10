# Video status log

Current review: [the complete source-only draft](fft-latency/SOURCE_PLAYBACK_REVIEW.md).
It remains unadopted and unapproved. History is retained in the
[29 November–6 December archive](STATUS_2026-11-29_2026-12-06.md) and the
[archive through 28 November](STATUS_ARCHIVE.md). Those dated records are
not the current review request.

## 10 December 2026 · evening, label caption-QA provenance accurately

Source: live PR #4 head 03397b5ac5bfba26bc4679e34486a62864b9641c;
fresh clone on codex/video-caption-provenance-20261210, continuing draft
PR #4 / codex/video-teaser-pacing. Read current main/#1/video README,
#1 AGENTS/ROADMAP/source registry/FFT notebook, current log/audit and open
PRs. #1–4 open/unmerged; #4 feedback empty. Root/video AGENTS/ROADMAP
absent. No research/notebook changes; Open Notebook deployment not assumed.

Bounded fix: new encoded-caption reports use reference_source_commit for
the hard-coded original audit baseline, not the misleading source_commit.
The actual helper bytes remain identified by script_sha256; execution head
is recorded separately here. No automatic Git/worktree attestation, new
CLI option or helper. Historical receipts keep their original keys/bytes.
Files: encoded_caption_audit.py, test_encoded_caption_audit.py,
fft-latency/ENCODED_CAPTION_AUDIT.md and this log. One synthetic mocked-
decoder report-assembly regression fails on the old key and passes after
the rename; also checks JSON round-trip, script hash, false approval and
existing-directory rejection before a second decoder call. Initial test
tuple-versus-JSON-array assertion corrected before reproducing the key bug.

Validation: uv sync --locked; uv run --locked python
-W error::DeprecationWarning -m unittest test_encoded_caption_audit
test_contrast_audit test_source_only_review test_package -v:
26 focused tests pass in 0.711s; git diff --check clean. Python 3.12.16 /
Pillow 12.3.0 retained; official Python JSON docs checked 10 December.
No full-suite/new real decode, render, visual/audio-sync or device review.
No movie/caption/math/measurement/asset/dependency/lock/archived receipt change.

Next: human review of the exact full source-only copy and companion text/image.
Blockers remain intended-device/accessibility and independent math/editorial/
rights review, audio/route choice, parent/package reconciliation, authorized
public destination and explicit exact-version publication approvals. No
technical render blocker. No upload/post/merge, account change, private/
operator data, paid service, new license clearance or additional automation.

## 10 December 2026 · morning, recheck caption QA on the exact movie

Source: live PR #4 head b385a3ec7f77d6424ff25e274a102c419d865707;
fresh clone on codex/video-caption-qa-recheck-20261210, continuing draft
PR #4 / codex/video-teaser-pacing. Read current main/#1/video README,
#1 AGENTS/ROADMAP/source registry/FFT notebook, status, open PRs and audit
code/evidence. #1–4 open/unmerged; #4 issue/review feedback empty.
Root/video AGENTS/ROADMAP absent on video head. Research untouched.

Bounded increment: validate yesterday's pixel-read maintenance against the
ACTUAL existing movie, rather than only source-derived fixtures. Recovered
the 732,406-byte exact review copy; hash matches 790584a8...dbeb5e before
the same in-memory bytes feed the decoder. All four complete sample records
(1212,1284,1356,1428) match archived encoded-caption-report.json exactly:
RGB hashes, captions/times, both core counts, extrema and unrounded ratios.
FFmpeg is now 7.1.6-0+deb13u1, versus archived 7.1.5; the initial comparison
stopped on that version-string difference, then a scoped comparison recorded
it explicitly. No cross-build or all-frame reproducibility generalization.

Files: fft-latency/ENCODED_CAPTION_AUDIT.md and this log. Original receipt,
renderer/helper code, pins/lock, source/captions/images/movie unchanged.
New report and five extracted PNGs remain ignored under out/. The dated audit
records actual execution head/current helper/report hashes separately from
the helper's retained historical source_commit field; no old receipt relabelled.

Validation: uv sync --locked; actual encoded_caption_audit.py extraction
with -W error::DeprecationWarning succeeds. Same warning-strict unittest
run of test_encoded_caption_audit test_contrast_audit test_source_only_review
test_package: 25 tests pass in 0.259s. No full-suite or whole-film verifier
claim. Existing loader checks twelve archived rendering sources and resolved
lesson/VTT identity. Python 3.12.16 / Pillow 12.3.0; same font hash.
git diff --check clean. Official FFmpeg select/Pillow deprecation docs
rechecked; no new tool choice, license clearance, paid service or dependency.

Inspected newly decoded 640-wide four-frame sheet and full-size 53.5s
stability frame: no clipping/wrong active category observed there. Footer
small; reading load still needs actual-device playback. No new encode,
equation/cue-cut/full playback or audio-sync evidence, no accessibility pass.
Next: human review of the exact full source-only film and companion text/image.
Exact blockers remain intended-device/accessibility and human math/editorial/
rights review, audio/route choice, parent/package reconciliation, authorized
public destination and explicit exact-version publication approvals. No
technical render blocker; no upload/post/merge, account change, private/
operator data, assumed Open Notebook deployment or additional automation.

## 9 December 2026 · evening, keep caption-core QA warning-clean

Source: live PR #4 head 74ff02930db19e3545da1dd503b3748ab9342c9c;
fresh clone on codex/video-source-review-20261209-evening, continuing
draft PR #4 / codex/video-teaser-pacing. Read current main/#1/video README,
#1 AGENTS/ROADMAP/source registry/FFT notebook, current status/content and
all open PR bodies. #1–4 remain open/unmerged; #4 issue/review feedback
empty. Root/video AGENTS/ROADMAP absent on video head. Research untouched.

Bounded maintenance increment discovered during full regression: the encoded
caption-core diagnostic used Pillow's deprecated Image.getdata in three
pixel reads. All four existing tests run, but three error with deprecation
warnings promoted to errors. Replace those reads with get_flattened_data,
supported by the unchanged pinned Pillow 12.3.0. Add a regression that blocks
getdata and treats deprecation warnings as errors. It fails before the fix
and passes after; no warning suppression added to production code.

Files: encoded_caption_audit.py, test_encoded_caption_audit.py and this log.
The mask erosion, pixel selection, luminance/extrema/ratio formula and
diagnostic limitations are unchanged. Four source-derived RGB fixtures give
exactly identical measurement dictionaries and eight mask byte sequences
against the previous implementation. These are NOT movie-decode samples.
Archived audit receipts/previews retain their original script identities;
none was regenerated or relabelled as new encoded evidence.

Validation: uv sync --locked; BEFORE edits the full workshop suite passes
242 tests in 164.550s. AFTER the fix, uv run --locked python
-W error::DeprecationWarning -m unittest test_encoded_caption_audit
test_contrast_audit test_source_only_review test_package -v passes all
25 focused tests in 0.557s. No final changed-source full-suite claim.
source_edit_map.py, source_narration.py, transcript_reading_view.py,
descriptive_transcript.py and fft_review_player.py --check pass without
writing; Node review-player logic check passes. Python 3.12.16 / locked
Pillow 12.3.0. git diff --check clean.

Official [Pillow deprecation guidance](https://pillow.readthedocs.io/en/stable/deprecations.html#image-getdata)
and [pixel-read API](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.get_flattened_data)
checked 9 December: replacement returns the same flattened pixel values
as a tuple. No renderer/tool selection, dependency/lock upgrade, new asset,
font/binary, paid service or blanket commercial-use clearance.

No film/caption/lesson/image changes, new encode/decode/visual inspection,
speech synchronization or device/readability/accessibility approval. Next:
human review of the exact full source-only copy and its companion text/image.
Exact blockers remain intended-device/accessibility and human math/editorial/
rights review, audio/route choice, parent/package reconciliation, authorized
public destination and explicit exact-version publication approvals. No
technical render blocker; no upload/post/merge, account change, private/
operator data, assumed Open Notebook deployment or additional automation.

## 9 December 2026 · morning, review the source-only arithmetic and claims

Source: live PR #4 head 07ca30a378f92b8c9c7ea8a280359528b7607a25;
fresh clone on codex/video-source-claim-review-20261209, continuing draft
PR #4 / codex/video-teaser-pacing. Read current main/#1/video README,
#1 AGENTS/ROADMAP/source registry/FFT notebook, active log, source-only
review/content and open PRs. #1–4 open/unmerged; #4 feedback empty.
Root/video AGENTS/ROADMAP absent on video head. Research untouched.

Bounded increment: append an assistant arithmetic/source-text review to
fft-latency/SOURCE_ONLY_REVIEW.md, covering all eight scenes/19 cues and
the matching description. Reproduce 20/2+80=90 ms, 10 ms saved, 10/9 total
gain and ideal 5/4 ceiling; distinguish assumptions, rounding, source-only
CTA and four separate complexity/stability/latency/readiness questions.
No contradiction found in inspected source scope; not independent human
math/editorial approval. Primary Amdahl paper scan and FFTW introduction/
accuracy comments rechecked; sources are context, not synthetic timing,
accuracy-preservation or operational evidence.

Files: that existing review document and this log only. No new helper,
tool/dependency/lock choice, lesson, caption, image, movie, speech or research
change. Validation: uv sync --locked; pinned manifest/rendering-source/
resolved-lesson/VTT hashes checked through descriptive_transcript.load();
independent Fraction diagnostic returns 90, 10, 1/10, 10/9 and 5/4.
uv run --locked python -m unittest test_amdahl_accounting
test_source_companion test_source_only_review test_package -v:
20 focused tests pass in 0.347s; post-document rerun passes in 0.349s.
git diff --check clean. Python 3.12.16 / locked Pillow 12.3.0.
No full-suite or encoded-media check; selected component-pixel tests do
not establish clipping, equation legibility or playback acceptance.

Next: human review of the exact full source-only film and companion text/image.
Exact blockers remain intended-device/accessibility and human math/editorial/
rights review, audio/route choice, parent/package reconciliation, authorized
public destination and explicit separate exact-version publication approvals.
No technical render blocker. No upload/post/merge, account change, private/
operator data, assumed deployment, paid service or additional automation.

## 8 December 2026 · evening, cross-check the edit and reading timelines

Source: live PR #4 head 01cd76c32ba38450b1feb8543d92c3ce73d3295a;
fresh clone on codex/video-timing-audit-20261208, continuing draft PR #4 /
codex/video-teaser-pacing. Read current main/#1/video README, #1 AGENTS/
ROADMAP/source registry/FFT notebook, active status, open PRs and current
map/sidecar/rehearsal data and validators. #1–4 open/unmerged; #4 combined
feedback empty. Root/video AGENTS/ROADMAP absent. Research untouched.

Bounded regression increment: compare every committed edit-map cue with
BOTH plain-text VTT and SRT, including exact text and start/end frames.
Independent integer-millisecond conversion checks frame-grid divisibility
before division; no rounding or reuse of the map's frame_at helper. Also
compare all optional rehearsal allocation windows/caption associations with
the map using exact Fraction conversion. Explicitly retain unrecorded,
unapproved/silent flags and the distinction between speech and reading copy.
Reuses the existing narrow sidecar test parser; no general-format claim.

Files: test_source_edit_map.py, README.md pointer and this log. No new
runtime/helper, renderer/tool selection, dependency/lock, source JSON,
generated map/sheet, VTT/SRT, image, movie, speech or math changes.

Validation: uv sync --locked; source_edit_map.py --check and
source_narration.py --check; uv run --locked python -m unittest
test_source_edit_map test_source_srt test_source_narration
test_descriptive_transcript -v. All 25 focused tests pass in 0.282s,
including the existing FFmpeg subtitle-only round-trip (no skip).
Three additional in-memory start-frame/end-frame/text mutations are each
detected by the new comparison; no fixtures written. git diff --check clean.
Python 3.12.16 / locked Pillow 12.3.0. Official Python Fraction docs checked
8 December; no new asset, font, binary, paid service or rights clearance.

These checks establish source consistency, NOT recorded speech alignment,
encoded caption/pixel acceptance, clipping/equation/device playback or
accessibility approval. No movie opened/rendered/decoded. Next: actual
human review of the exact source-only film and supporting article/image.
Open blockers remain intended-device/accessibility and math/editorial/rights
review, audio/route choice, parent/package reconciliation, approved public
destination and explicit separate exact-version video/post publication
approval. No technical render blocker. No upload/post/merge, account change,
private/operator data, assumed Open Notebook deployment or new automation.

## 8 December 2026 · reject contradictory companion scenarios

Source: live PR #4 head 7e53d578bf89b27664418099236d5b8ed56a1cff;
fresh clone on codex/video-companion-fit-20261208, continuing draft PR #4 /
codex/video-teaser-pacing. Read main/#1/video README, #1 AGENTS/ROADMAP,
source registry/full FFT notebook, current log, open PRs and figure code/data.
#1–4 open/unmerged; #4 combined feedback empty. Root/video AGENTS/ROADMAP
absent on video head. No notebook/research conclusions changed.

Reproduced a reuse bug with an in-memory 1.25× component-gain fixture:
20->16 ms Fourier work, 96 ms total, but heading/alt text still said halving.
The pinned 2× pilot was NOT affected. Add a shared halving-only guard to
geometry and copy resolution, which rendering/export invoke before pixels
or output folders. Other gains require an explicit copy/design review,
not a silent broadening of this illustration's narrow teaching contract.

Files: companion_figure.py, test_companion_figure.py,
fft-latency/COMPANION_FIGURE.md, fft-latency/companion-figure/report.json,
and this log. New 1.25/1.6/4× rejection and no-output tests fail on old code
and pass with the guard. Preserve the independent off-pixel/overflow tests.
Refresh only the report's source baseline/renderer hash; current PNGs and
alt text regenerate byte-identically into a NEW ignored folder. No image,
copy JSON, lesson/model, font, video, captions or optional speech changes.

Validation: uv sync --locked; baseline suite launched before this edit:
uv run --locked python -m unittest discover -v, 238 tests pass in 135.347s.
Final changed-source focused run: uv run --locked python -m unittest
test_companion_figure test_source_companion test_package -v, 19 tests pass
in 0.370s. Exact output comparisons and report cmp pass; whitespace clean.
No final changed-source full-suite claim. Python 3.12.16 / locked Pillow
12.3.0; no dependency/lock change. Official unittest.mock, Pillow drawing
docs/license checked 8 December; no new rendering-tool or asset choice,
bundled font/binary, paid service or blanket rights clearance.

No new image inspection, encoded-media/equation/clipping/playback or speech
sync evidence. Next: human review of the exact source-only film and its
article/image/alt text. Open blockers: intended-device/accessibility,
human math/editorial/rights review, audio/route choice, parent/package
reconciliation, approved public destination and explicit separate exact-version
video/post publication approval. No technical render blocker; no upload,
post, merge, account change, private/operator data, assumed Open Notebook
deployment or additional automation.

## 7 December 2026 · evening, keep the production handoff short

Source: live PR #4 head 1491ab9a1a1b27825a70adf8fa1c9cfba40bb1e3;
fresh clone on codex/video-review-note-20261207, continuing draft PR #4 /
codex/video-teaser-pacing. Read current main/#1/video README, #1 AGENTS/
ROADMAP/source registry/FFT notebook, active log and all open PR bodies.
#1–4 remain open/unmerged; #4 issue/review feedback empty. Root/video
AGENTS/ROADMAP absent on the video head. No research conclusions changed.

Bounded maintenance: retain the current 7 December illustration entry here;
move the sixteen dated 29 November–6 December entries verbatim into
STATUS_2026-11-29_2026-12-06.md. Keep STATUS_ARCHIVE.md unchanged and link
both historical ranges from this log. No new helper, runtime or render variant.
Files: STATUS.md and STATUS_2026-11-29_2026-12-06.md, both under videos/.

Validation: compare every moved/retained entry byte-for-byte with the source
commit, verify date order/count and local Markdown-link targets; run the
existing package/source-companion/illustration regressions and whitespace check.
All 17 focused tests pass in 0.369s; Python 3.12.16 / locked Pillow 12.3.0.
All 48,812 moved bytes and 3,320 retained bytes compare exactly; moved-entry
SHA256 is recorded in the archive header. One trailing separator newline
was restored before the passing byte check; no historical text changed.
All seven local Markdown-link targets resolve; date order/count and
git diff --check pass. Earlier archive unchanged. No dependency/lock,
renderer, model, script, image, caption, speech or movie content changes.
No new render/decode/frame/clipping/equation/playback/audio-sync evidence.

Next: human review of the exact source-only film, plus its supporting
article/image/alt text. Open blockers remain intended-device/accessibility,
human math/editorial/rights review, audio/source-only route choice,
parent/package reconciliation, approved public video destination and explicit
separate exact-version video/post publication approval. No technical render
blocker. No upload/post/merge, paid service, account change, private/operator
data, Open Notebook deployment assumption or additional automation.

## 7 December 2026 · original source-only companion illustration

Source: live PR #4 head de897b0902ffdc9385ddd5ed788040d14a8b2b62;
fresh clone on codex/video-source-timeline-check-20261207, continuing
draft PR #4 / codex/video-teaser-pacing. Read current main/#1/video README,
#1 AGENTS/ROADMAP/source registry/FFT notebook, current status, source-only
article/lesson, existing thumbnail/provenance/model helpers and open PRs.
#1–4 remain open/unmerged; #4 combined feedback empty. Root/video AGENTS
and ROADMAP absent on video head. No notebook/research conclusions changed.

Bounded increment: original static before/after artwork for the previously
unillustrated current source-only companion, not another video cut. Same
10 px/ms scale, Fourier widths 200->100 px, other work 800->800 px,
total widths 1000->900 px. Distinguish 10% less elapsed time from the
100/90≈1.11× ratio; explicit sequential/same-accuracy/no-added-overhead/
unchanged-other-work assumptions and synthetic/non-benchmark qualifier.
Copy and generated alt text are separate from rendering. Image appears
after the article's prediction and numerical answer, not before the reveal.

Files: companion_figure.py, test_companion_figure.py,
fft-latency/companion-figure.json, fft-latency/COMPANION_FIGURE.md,
fft-latency/companion-figure/{figure-1280.png,figure-640.png,alt.txt,report.json},
SOURCE_COMPANION_DRAFT.md image/editorial note, README.md and this log.
Report records source/copy/font/output hashes, pinned model identity,
exact bar geometry and actual glyph bounds. All work stays under videos/.

Validation: uv sync --locked; uv run --locked python companion_figure.py
--out fft-latency/companion-figure; uv run --locked python -m unittest
test_companion_figure test_source_companion test_package -v. All 17 focused
tests pass in 0.301s: geometry/pixels, numeric/alt scope, article placement,
overflow/off-grid rejection, exact same-environment output reproduction and
no-overwrite, plus companion/package regressions. git diff --check clean.
Initial 10 ms label failed fit; horizontal inset corrected, without changing
type size or proportions, before successful render. Python 3.12.16,
locked Pillow 12.3.0; no dependency/lockfile change. Official Pillow docs/
MIT-CMU and DejaVu terms checked 7 December; system font rasterized only,
no font/binary bundled or blanket commercial-rights clearance.

Inspected both full 1280×720 and 640×360 PNGs: totals, component labels,
approximation/percent and assumptions visible, no clipping observed in
these samples. Minimum 24 px source/12 px half-size footnotes still need
intended-device judgement. Static-image inspection is not a Substack preview,
accessibility certification, encoded-frame, movie playback or speech-sync
check. Existing movie/captions/renderer/model/optional speech unchanged.

Next: review image/alt text with the companion on the intended publishing
surface. Open blockers remain human math/editorial/rights, actual-device/
accessibility review, audio/source-only route choice, parent/package
reconciliation, approved video destination and separate exact-version video/
post publication approval. No technical render blocker. No upload/post/merge,
paid service, private/operator data, account change, assumed Open Notebook
deployment or additional automation.

Earlier dated entries are preserved in the linked archives above.
