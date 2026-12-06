# Video status log

Current review: [the complete source-only draft](fft-latency/SOURCE_PLAYBACK_REVIEW.md).
It remains unadopted and unapproved. [History through 28 November 2026](STATUS_ARCHIVE.md)
preserves earlier copies, tests and decisions; it is not the current review request.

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

## 6 December 2026 · evening, frame-exact source edit map

Source: live PR #4 head 862acc7babd48cf695c19a63d2f8111098185f7e;
fresh clone, codex/video-source-shotlist-20261206, continuing draft PR #4 /
codex/video-teaser-pacing. Read current README, #1 AGENTS/ROADMAP/source
registry/FFT notebook, open PRs #1–4, video status and pinned source-only
lesson/render/caption evidence. #1–4 remain open/unmerged; #4 feedback empty.
Root/video AGENTS/ROADMAP absent on video head. Research untouched.

Add source_edit_map.py, test_source_edit_map.py, fft-latency/source-edit-map.json
and fft-latency/SOURCE_EDIT_MAP.md; add README/storyboard pointers and this log.
The generated map separates eight scenes, 19 caption ranges, four active
panels and three motion/equation landmarks. Exact rational boundaries reject
off-grid times instead of rounding; ranges are zero-based [start, end).
The current source-only ending is [1680, 1920), not the historical v7 ending.
Transition-end frames 504/1032 are distinct from equation entry at 1068.

Validation: uv sync --locked; uv run --locked python source_edit_map.py --write
then --check; uv run --locked python -m unittest test_source_edit_map
test_descriptive_transcript test_package -v. All 21 focused tests pass in
0.153s, including complete frame coverage, pin/freshness checks, invalid-input
rejection and check-only nonmutation. git diff --check clean. Python 3.12.16;
no dependency/lockfile change. Official Python Fraction docs/license checked
6 December; no new rendering tool, asset or licensing selection.

No movie read/decoded/rendered; its hash is referenced, not freshly verified.
Movie, VTT, renderer, lesson and optional unrecorded narration unchanged.
No new clipping/equation/device-playback or speech-sync evidence or approval.
Next: use the exact-copy playback worksheet and this edit map for human review.
Open blockers: source-only route/audio choice, intended-device/accessibility,
human math/editorial/rights review, parent/package reconciliation, approved
public destination and explicit exact-version publication approval. No technical
render blocker. No upload/post/merge, paid service, private/operator data,
account change, Open Notebook deployment assumption or new automation.

## 6 December 2026 · source-only writing companion, unpublished

Source: live PR #4 head 33f92adeb9f50327ae09b83425e366e4e71167ed;
fresh clone/exact-head codex/video-* branch, continuing draft PR #4 /
codex/video-teaser-pacing. Read main/project/video README, #1 AGENTS/
ROADMAP/source registry/FFT notebook, status, current source-only description,
historical v7 article, Amdahl source note and package tests. Root/video
AGENTS/ROADMAP absent on video head; #1–4 open/unmerged, #4 feedback empty.
No research conclusions changed.

Bounded writing increment: v7's companion asks for a hosted interactive
lesson, whereas the current review focus offers source code. Add a separate
SOURCE_COMPANION_DRAFT.md with original short reader copy, the exact same
synthetic arithmetic/assumptions, four distinctions, concept links, source-only
CTA and current source credits. It retains an unresolved approved-video
destination placeholder and explicit publication gates. Add only a pointer
to the historical SUBSTACK_DRAFT.md, preserving that article's copy/gates.
Neither route/article is adopted. No post created, uploaded or published.

Files: fft-latency/SOURCE_COMPANION_DRAFT.md, test_source_companion.py,
fft-latency/SUBSTACK_DRAFT.md pointer, README.md and this log. The current
reference movie/hash is identified without granting access or claiming a
fresh local movie check. The marked reader copy is separate from editorial
notes. No illustration, new voice, private/operator data or research claim.
Original Amdahl scan, FFTW author accuracy notes and creator Fourier lesson
checked 6 December 2026; notebook source inspected at immutable #1 head.
Roles remain historical context, error context, inspiration and synthetic
code, not operational evidence or rights to reuse third-party assets.

Validation from videos/: uv sync --locked; uv run --locked python -m unittest
test_source_companion test_package -v. All 12 focused tests pass in 0.063s:
pinned current-source identity, exact model block, public source links,
source-only CTA/limitations, and existing v7 package regressions. Checks are
literal drift guards, not semantic/editorial approval or Substack/device
display tests. Whitespace clean; no full-suite claim. Python 3.12.16 and
locked Pillow 12.3.0; no dependency/lock or renderer/tool selection change.

Movie, captions, lesson/model, renderer, speech and prior media evidence
unchanged. No render, frame/clipping/equation/decode/audio-sync or full-device
playback check for unchanged media. Next: review this copy alongside the
exact source-only film and choose the release route. Human math/editorial/
rights, intended-device/accessibility and illustration review, audio choice,
approved public video destination, parent/candidate/package reconciliation
and explicit separate video/post publication approvals remain open. No
technical render blocker. No merge/deployment, paid service, account/sharing/
settings change, Open Notebook deployment assumption or new automation.

## 5 December 2026 · evening, primary-source attribution for the bottleneck formula

Source: live PR #4 head 82dd51bf3523a4a76a18b87f2ec8dba4ebfddf9b;
fresh clone/exact-head codex/video-* branch, continuing
codex/video-teaser-pacing / draft PR #4. Read current main/project/video
README, #1 AGENTS/ROADMAP/source registry/FFT notebook, status, storyboard,
current formula/model and source-only description. Root/video AGENTS/ROADMAP
absent on video head; open PRs #1–4 unmerged, #4 combined feedback empty.
No research conclusions changed.

The film already says “Amdahl-style accounting” at 30–40 s, but its source-only
description lacked the historical citation. Add fft-latency/AMDAHL_SOURCE_NOTE.md
with original additive-time derivation, exact pilot mapping, ceiling and
boundary qualifications; add the primary citation to the matching UNPUBLISHED
description in SOURCE_ONLY_REVIEW.md and a README pointer. Distinguish improved
elapsed-time share f from unchanged share 1-f, instruction-count fractions
and processor counts. The original 1967 hardware discussion is context,
not evidence for our synthetic timings, current hardware or grid readiness.

Read the original scan at https://www.cs.cmu.edu/~18742/papers/Amdahl1967.pdf
and the indexed ACM publisher record (DOI 10.1145/1465482.1465560), checked
5 December 2026. Direct DOI/ACM opens failed in the retrieval route; the scan
was readable. Link/citation only: no paper scan/figure/passage or historical
benchmark data copied into the repository/movie. ACM permission conditions
do not imply blanket commercial republication rights. No new renderer/tool,
asset, font, voice, binary, dependency or lock change; existing licensing
caveats remain. Open Notebook deployment is not assumed.

Validation: added test_amdahl_accounting.py; from videos/, uv sync --locked;
uv run --locked python -m unittest test_amdahl_accounting test_package -v.
All 11 focused tests pass in 0.085s, including 108 exact-rational interior
parameter mappings, unit rescaling, pilot 10/9 and 5/4 factors, and unchanged
renderer rejection of boundary cases. Python 3.12.16, locked Pillow 12.3.0;
whitespace check clean. Finite checks supplement the displayed derivation,
not historical/hardware validation or a full publishing-package audit.
Files: the source note, test, SOURCE_ONLY_REVIEW.md, README.md and this log.

Movie/captions/lesson/model/renderers/speech/source-end cards and prior media
evidence unchanged. No render, frame/clipping/equation/decode/device-playback
or audio-sync check performed for unchanged pixels; no finished-video claim.
Next: human mathematical/editorial attribution review alongside the existing
exact-copy review. Audio/route choice, intended-device/accessibility and
rights review, parent reconciliation and explicit exact-version publication
approval remain open; no technical render blocker. No upload/post, merge,
deployment, paid service, account/sharing/settings change, private/operator
data or additional automation.

## 5 December 2026 · prevent numeric shorthand from understating rehearsal load

Source: live PR #4 head 0274acac7560b699c23d1adb355462573e590b87;
fresh clone/exact-head codex/video-* branch, continuing the existing
codex/video-teaser-pacing / draft PR #4. Read current main/project/video
README, #1 AGENTS/ROADMAP/source registry/FFT notebook, status, source-only
rehearsal generator/tests and pinned lesson/caption sources. Root/video
AGENTS/ROADMAP remain absent on the video head. Open PRs #1–4 remain
unmerged; #4 combined feedback empty. No research conclusions changed.

Reproduced one real checker gap before editing: proposed speech
"Use 100/90 for 1.11× overall." passed as THREE words and 45 mechanical
wpm because the old regex silently discarded the numbers and symbols.
That is not a usable reading-budget estimate for such input. Add an
explicit narrow English spoken-copy alphabet check BEFORE tokenization;
require numbers/symbols to be spelled out by the editor rather than
guessing pronunciation. Unsupported Unicode, digits, equations and control
characters fail. Existing apostrophe/hyphen handling and all actual spoken
copy/counts/windows stay unchanged: 154 words, two planned pause seconds,
max cue 146.67 mechanical wpm. Numeric caption/time notation stays valid.
This fixes only the current source-only rehearsal checker, not the separate
historical v7 preparation tool. It is NOT mathematical validation, automatic
pronunciation/acronym-duration estimation or measured speech pacing.

Files: source_narration.py, test_source_narration.py,
fft-latency/SOURCE_NARRATION.md (derived editor-rule paragraph only),
README.md and this log. No speech JSON, movie, VTT/SRT, lesson, renderer,
prior media evidence, notebook, research, dependency or lockfile change.
The complete generated sheet was regenerated and checked, not a new script
variant or an adopted narrated candidate. No audio/voice was created.

Validation from videos/: uv sync --locked; uv run --locked python
source_narration.py --write; uv run --locked python source_narration.py
--check; uv run --locked python -m unittest test_source_narration
test_descriptive_transcript test_narration_script -q. All 19 focused tests
pass in 0.046s; 18 new malformed/shorthand speech fixtures are rejected,
including ASCII/Arabic/full-width numerals, fractions, exponents, math
symbols, unsupported punctuation and controls. Spelled-out copy and exact
existing word counts still pass. The old preparation tests and current
caption association/check-only no-write checks still pass. Whitespace clean;
no full-suite claim. Python 3.12.16 and locked Pillow 12.3.0.

Official Python 3.12 regular-expression documentation, built-in type
documentation and license checked 5 December 2026:
https://docs.python.org/3.12/library/re.html,
https://docs.python.org/3.12/library/stdtypes.html,
https://docs.python.org/3.12/license.html. No new renderer/tool selection,
bundled binary/font, paid service or blanket commercial clearance; existing
external build/font/codec caveats remain. No operational/telemetry claim.

No new render, decoded-frame/clipping/equation inspection or complete
device playback: pixels did not change. Speech sync remains not applicable,
not passed. Next: audio-format/source-only route decision, then a consented
human read only if chosen, actual listening/timing and a separately identified
caption/candidate update. Complete intended-device review, human mathematical/
editorial/rights/accessibility review, parent reconciliation and explicit
exact-version publication approval remain open. No technical render blocker.
No upload/post, merge, deployment, purchase, private/operator data, account/
sharing/settings change, Open Notebook deployment assumption or new automation.

## 4 December 2026 · evening, source-only human recording option

Source: live PR #4 head 72cf87f82dcb3a7879d62ec335ec7d3eb89df621;
fresh exact-head codex/video-* worktree continuing
codex/video-teaser-pacing / draft PR #4. Read current main/project/video
README, #1 AGENTS/ROADMAP/source registry/FFT notebook, current status,
source-only manifest/resolved lesson/VTT/playback sheet and old narration.
Root/video AGENTS/ROADMAP absent on the video head; #1–4 still open and
unmerged, #4 combined feedback empty. Research conclusions untouched.

Bounded text production increment: the optional old narration brief
references frozen v7, not the current source-only review. Preserve it and
add a separate original recording option for this exact copy. Pair all
19 current caption windows with speakable numbers and proposed speech;
retain the actual source-code-only ending and no-live-lesson disclosure.
All four assumptions, the 90 ms result, 1.11x quotient, 1.25x ceiling and
complexity/stability/latency/readiness distinction remain explicit. Content
and rendering remain separate. This is NOT a decision to narrate or adopt
the source-only route; the silent movie remains unchanged and unapproved.

Files: fft-latency/source-narration.json, source_narration.py,
test_source_narration.py, derived fft-latency/SOURCE_NARRATION.md,
README.md, a pointer in fft-latency/NARRATION_BRIEF.md, and this log.
The existing descriptive-transcript loader checks the pinned manifest,
resolved lesson, VTT and twelve render-source hashes before deriving the
sheet. This is repository identity, not a fresh local MP4 hash/decode.
No movie is loaded or supplied by this text generator.

Read the generated 19-row sheet against the current reading captions.
It contains 154 mechanically counted words, two planned pause seconds,
115.50 wpm across 80 s; max cue 146.67 wpm. These are planning counts,
not actual speaking duration or comprehension evidence. The sheet flags
22–26 s extra spoken accuracy/overhead information as a concurrent-load
issue requiring listening/editorial review. Speech is NOT verbatim VTT:
future captions must follow the actual authorized take. No recorded voice,
synthetic placeholder, cloning, music, new asset or creator imitation.

Validation from videos/: uv sync --locked; uv run --locked python
source_narration.py --write; uv run --locked python source_narration.py
--check; uv run --locked python -m unittest test_source_narration
test_descriptive_transcript test_narration_script -q. All 17 focused tests
pass in 0.042s, including wrong movie/status/approval, timing, invalid pause,
rate/text, generated-sheet association and check-only no-write negatives.
The unchanged old rehearsal still passes its tests. Python 3.12.16,
locked Pillow 12.3.0; no dependency/lock change. No full-suite claim.

Official Python JSON documentation/license and FFTW author accuracy notes
checked 4 December 2026: https://docs.python.org/3/library/json.html,
https://docs.python.org/3/license.html, https://fftw.org/accuracy/comments.html.
The /3 docs currently describe a newer Python than the tested runtime.
No new renderer selected, binary bundled or blanket commercial rights
clearance; existing external build/font/codec caveats remain.

No new render, frame/clipping/encoded timing or full-device playback check:
pixels and all movie/caption/render evidence are unchanged. No audio exists;
speech/caption sync is not applicable, not passed. Next: choose silent or
human narration; only if the latter is chosen obtain a consented human read,
log actual timings and align/retime a separately identified candidate.
No technical rendering blocker. Audio choice/voice authorization, complete
intended-device playback, human math/editorial/rights and accessible playback,
source-only adoption, parent reconciliation and explicit exact-version
publication approval remain open. No public posting, merge, deployment,
purchase, account/sharing/settings change, operator/private data, Open Notebook
deployment assumption or new automation.

## 4 December 2026 · inspect existing MP4 top-level index placement

Source: live PR #4 head d4a3360254baea9a2d9a7693af5a7e3e98ad00e3;
fresh exact-head codex/video-* worktree, continuing
codex/video-teaser-pacing / PR #4. Read main/project/video README,
#1 AGENTS/ROADMAP/source registry/FFT notebook, status and exact-copy sources.
Main/video root AGENTS/ROADMAP remain absent; #1–4 open/unmerged,
#4 draft, combined feedback empty. No research conclusions changed.

One bounded delivery-layout check on the SAME exact source-only movie:
walk its actual top-level size/type headers, not an embedded-string search
or the renderer's requested faststart flag. Byte order is ftyp (0/32),
moov (32/23814), free (23846/8), mdat (23854/708552), using offset/size.
The index box ends before the first media box; payload begins at byte
23,862. All 732,406 bytes accounted for; no top-level moof box found.
This is NOT a nested-box/sample-table validator, proof of nonfragmentation
inside metadata, codec test, HTTP/range/progressive-loading test or actual
native/browser/tablet playback. No compatibility or accessibility gate passed.

Files: source_container_layout.py, test_source_container_layout.py,
fft-latency/source-only-review/container-layout-check-20261204.json,
README.md and this log. Common top-level base/extended-size and terminal
size-to-EOF handling only; unexpected layouts stop rather than remux.
The CLI checks the exact movie/caption/resolved-lesson/12-render-source
pins, parses immutable local bytes, then rechecks input/evidence pins.
It creates one NEW receipt exclusively and never changes the movie.
No fresh decoder run or frame inspection is claimed; receipt explicitly
records full_decode_performed=false and publication_approved=false.

Validation from videos/: uv sync --locked; uv run --locked python
source_container_layout.py <existing-exact-movie> --out
fft-latency/source-only-review/container-layout-check-20261204.json;
uv run --locked python -m unittest test_source_container_layout
test_verify_source_review test_package -v. All 22 tests pass in 0.076s.
Cases include payload words that look like box names, early/late index,
extended/terminal sizes, truncated/overrun/too-small boxes, wrong narrow
profiles, existing-receipt no-write and archived source/receipt scope.
The expected verifier overwrite error is a passing negative test.
Python 3.12.16 and locked Pillow 12.3.0; no dependency/lock change.
After the README/log edit, the same 22 focused tests pass in 0.090s;
final whitespace check passes. No full-suite run claimed.

Official FFmpeg MOV/MP4/faststart guidance and legal page checked
4 December 2026: https://ffmpeg.org/ffmpeg-formats.html and
https://ffmpeg.org/legal.html. They explain front-loaded metadata; they do
not validate this file's actual loading/player behavior. Existing external
build/font/codec caveats remain. No renderer/tool/license selection changed,
binary/font/asset/voice added, purchase or blanket commercial clearance.

Movie/captions/content, renderer, prior evidence, notebooks and research
unchanged. No new render, remux or alternative candidate. Next: preserve
the same file and obtain a complete intended-device review, especially
49–61 s and 70–80 s, before one observed fix. Human math/editorial/rights,
accessible playback, audio choice/retiming, source-only adoption, parent
reconciliation and exact-version publication approval remain open. No
technical render blocker; missing human/device evidence is not supplied by
this byte-layout check. No publication/merge/deployment, account/sharing/
settings change, private/operator data, Open Notebook deployment assumption
or new automation.

## 3 December 2026 · evening, encoded motion-landmark boundary samples

Source: live PR #4 head 86b1abd069ee89cd43b0365cb67bfa649a4a7c9b;
fresh exact-head codex/video-* worktree, continuing existing
codex/video-teaser-pacing / PR #4. Read main/project/video README,
#1 AGENTS/ROADMAP/source registry/FFT notebook, current status/history,
prior 16-frame/caption audits, render/source-only and verification sources.
Main/video root AGENTS/ROADMAP absent; open #1–4 remain unmerged,
#4 draft with no combined feedback. No research conclusions changed.

Bounded media check, not another cut: decode six frames around three
landmarks in the SAME exact full source-only review. Prior text comparison
sampled 21/43/44.5 s but not the immediately preceding motion-end frames.
New pairs 503/504, 1031/1032 and 1067/1068 show the expected transition
arrow-to-final label changes at 21/43 s and the 1.25x equation reveal at
44.5 s. Inspected all six unscaled native crops in the archived sheet;
no clipping or unreadable equation symbol observed there. The preceding
bar widths already look settled at pixel resolution: do not infer exact
continuous completion or millisecond values from those raster widths.
No full human/device playback, all-frame motion, pacing or readability pass.

Files: motion_landmark_samples.py, test_motion_landmark_samples.py,
fft-latency/MOTION_LANDMARK_CHECK.md, motion-landmarks/report.json and
motion-landmarks/motion-landmarks.png, README.md and this log. The PNG is
an original decoded-crop QA sheet, not a video or new release candidate;
the six native PNGs are reproducible local outputs, not bundled. No private
movie path/identifier or access grant is in the public receipt. Movie/captions,
lesson/descriptive copy, renderer, prior evidence, notebooks and research
unchanged. No source template or new movie encoded.

Validation from videos/: uv sync --locked; uv run --locked python
motion_landmark_samples.py <existing-exact-movie> --out <new-directory>;
uv run --locked python -m unittest test_motion_landmark_samples
test_verify_source_review test_package -q. All 22 tests pass in 0.091s;
the expected verifier overwrite-rejection message is a passing negative test.
Sampler verifies exact input/caption/resolved-lesson/12-render-source pins,
all 1,920 timestamps and full decode, then decodes immutable input bytes;
six native RGB PNGs produced, source/input pins rechecked before receipt.
Tests check exact landmark selection, crop geometry, non-frame/cue-structure
rejection, changed-input/existing-output stops, and archived source/sheet
identity. No OCR or pixel-score acceptance claim. Final whitespace passes.

Runtime: locked Pillow 12.3.0, Python 3.12.16, external FFmpeg/FFprobe
7.1.5-0+deb13u1. A preliminary unlocked sheet used Pillow 13; final evidence
was generated afresh under the lock into a separate folder and viewed again.
No dependency/lock/renderer choice changed. Rechecked official FFmpeg select
and legal guidance; existing external-build/font/codec caveats remain.
No bundled binary/font, external asset/voice, payment or blanket rights claim.

Next: preserve this movie on the sampled evidence and obtain complete
intended-device playback, especially 49–61 s and 70–80 s, before one observed
fix. Human math/editorial/rights, text-equivalence/accessibility, device/browser
behavior, audio choice/retiming, source-only adoption, parent reconciliation
and publication approval remain open. No technical render blocker; actual
human/device evidence still missing. No new audio (speech sync not applicable),
publication/merge/deployment, account/settings/sharing change, private/operator
data, Open Notebook deployment assumption or automation.

## 3 December 2026 · check caption-to-window associations in the reading view

Source: live PR #4 head 4a2392f4e6cad3927776f34695f29212b308278b;
fresh exact-head codex/video-* worktree, continuing existing
codex/video-teaser-pacing / PR #4. Read main/project/video README,
#1 AGENTS/ROADMAP/source registry/FFT notebook, current video status,
reading-view generator/tests, descriptive data, SRT checks and handoffs.
Main/video root AGENTS/ROADMAP absent; #1–4 remain open/unmerged,
#4 draft with no combined feedback. No research conclusions touched.

Found a narrow test gap, NOT an observed movie or reading-copy error:
the reading-view guard checked global word presence and timeline endpoints,
but could accept text assigned to the wrong interior cue. Extend its existing
test-only HTML parser to retain each cue label and active panel together.
Compare every ordered caption/time tuple with the pinned WebVTT through the
existing plain-text fixture parser; compare all visible time labels with
their attributes using exact millisecond arithmetic, and each active panel
with its expected cue. No new production parser or format support claimed.

Files: test_transcript_reading_view.py and this log. Added five in-memory
negative controls: swapped captions, swapped panels, shifted interior
attribute, shifted visible time, and reordered whole cues. All retain the
old global caption/panel-presence checks, but the new association checks
reject them. The actual generated HTML remains byte-for-byte untouched.
Fixtures do not change a public lesson, movie, caption, source or manifest.

Validation from videos/: python3 -m unittest test_transcript_reading_view
test_descriptive_transcript test_source_srt test_package -q;
27 tests pass in 0.182s on Python 3.12.16, including the existing FFmpeg
subtitle-container round-trip (not skipped). No movie encode/decode or
audio synchronization test: the reading track is silent, not speech.
Whitespace check passes. No full-suite or browser/device/zoom/keyboard/
assistive-tech, pixel/clipping/equation inspection or human review claimed.
After the log edit, all 16 reading-view/package tests pass in 0.076s;
final whitespace check passes.

Official Python 3.12 HTMLParser documentation checked 3 December 2026:
https://docs.python.org/3.12/library/html.parser.html.
The parser is not a browser DOM or validator; this guard handles only the
archive's explicit plain-text HTML profile, not arbitrary HTML or visual
equivalence. No dependency/lock, renderer/tool/license choice, source
copy, asset or voice changed. No new draft/render or access route.

Next remains an actual narrow-width/zoom check of the optional reading view
and complete intended-device playback of the SAME full source-only movie,
then one observed fix. Human math/editorial/rights, text-equivalence/
assistive-tech/device playback, audio choice/retiming, source-only adoption,
parent reconciliation and exact-version publication approval remain open.
No technical render blocker; missing human/device evidence is not supplied
by these tests. Nothing published/merged/deployed/purchased; no account,
sharing or settings change, private/operator data, Open Notebook deployment
assumption, research edit or new automation.

## 2 December 2026 · evening, self-contained descriptive reading view

Source: live PR #4 head 585f0c9fdb5045a9aa4d9edc6efaa3d7ff659a32;
fresh exact-head codex/video-* worktree, continuing the existing
codex/video-teaser-pacing / PR #4. Read current main README/inventory,
#1 README/AGENTS/ROADMAP/source registry/FFT notebook, video README/status,
descriptive-transcript data/generator/tests and source-only handoffs.
Main/video root AGENTS/ROADMAP remain absent. Open #1–4 unchanged/unmerged;
#4 is draft, combined feedback empty. No research work performed.

Added a self-contained HTML reading view of the SAME source-only descriptive
alternative, not a new movie/candidate, narration or revised lesson text.
It derives all eight scene descriptions, 19 cue texts/times, four active
panels, assumptions, source links and movie identity from the existing pinned
data. A scene index, skip link, single column, relative type and wrapping
hash text support enlargement in the source design; actual browser/device
reflow and assistive-technology behavior remain untested. No claim of an
accessibility pass, human equivalence review or normal-speed playback.

Files: transcript_reading_view.py, test_transcript_reading_view.py,
fft-latency/DESCRIPTIVE_TRANSCRIPT.html, README.md and this log.
Standard-library generation only; no dependency/lock, renderer, font or
license selection changed. HTML uses system fonts, no script/media/resource
loads or server. Only explicit public HTTPS source links leave the file if
followed; no movie delivery route, private identifier, account or sharing
grant added. The existing Markdown and movie/captions remain unchanged.

Validation from videos/: python3 transcript_reading_view.py --write, then
--check; python3 -m unittest test_transcript_reading_view
test_descriptive_transcript test_package test_verify_source_review -v.
All 31 focused tests pass in 0.094s: generated freshness, full derived-text
coverage, timing labels, unique/valid fragment targets, source-design guards,
escaped fixture markup/rejected active links, no automatic resource tags,
check-mode no-write, and existing pin/drift/scope/privacy guards.
An initial CSS guard falsely matched line-height as fixed height; corrected
it to match a height property before the passing run. The expected verifier
overwrite-rejection error is a passing negative test. No full-suite,
browser screenshot/layout/zoom/keyboard test, fresh movie encode/decode,
pixel/clipping/equation inspection or audio-sync review claimed.
Runtime: Python 3.12.16. After the log/README edits, 14 reading-view/package
tests pass in 0.068s; final whitespace check passes. HTML is 11,415 bytes.

Official W3C WAI transcript and reflow guidance checked 2 December 2026:
https://www.w3.org/WAI/media/av/transcripts/ and
https://www.w3.org/WAI/WCAG22/Understanding/reflow.html.
These informed design, not a conformance determination. Next: review this
optional file at narrow width/zoom in an existing browser, and collect the
still-needed complete intended-device movie pass before one observed fix.
If the file cannot open, retain the Markdown alternative; reading either is
not playback evidence. Exact open gates: human math/editorial/rights,
text-equivalence/assistive-tech/device playback, audio choice/retiming,
source-only adoption, parent reconciliation and publication approval.
No technical render blocker; human feedback and actual-device validation
remain missing. Nothing published/merged/deployed/purchased; no account
change, Open Notebook deployment assumption, operator data or automation.

## 2 December 2026 · recover the complete review copy for direct handoff

Source: live PR #4 head 0f48bd9e434604ab4438178d09f11522183940dc;
fresh exact-head codex/video-* worktree, continuing
codex/video-teaser-pacing / PR #4. Read current main/project README,
#1 AGENTS/ROADMAP/source registry/FFT notebook, video README/status,
source-only worksheet and verifier; inspected open PRs #1–4 and #4 feedback.
#1 remains unmerged; #4 remains draft with no new feedback. No research edits.

Recovered the existing full fft-source-only-review.mp4 for a direct owner
handoff in this run. This is the SAME 80-second, silent, unadopted copy,
not a new render, the ten-second ending excerpt or older v7. Movie size
732,406 bytes; SHA256
790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e.
No private file IDs, download URLs or local recovery paths are committed.
Recovery and technical verification do not prove that the chat player or
a reviewer's intended device can play it successfully.

Files: this log and fft-latency/source-only-review/copy-check-20261202.json.
The new dated receipt preserves the earlier receipt without replacement.
From videos/: uv sync --locked; uv run --locked python
verify_source_review.py <recovered-local-movie> --out <new-local-report>;
uv run --locked python -m unittest test_verify_source_review test_package -v.
All 17 focused tests pass in 0.086s; the overwrite-rejection CLI error is an
expected negative test. Fresh environment: Python 3.12.16, pinned Pillow
12.3.0; external FFmpeg/FFprobe 7.1.5-0+deb13u1. The exact movie/caption,
pinned manifest, resolved lesson and all twelve render-source identities
match; all 1,920 frame timestamps and media properties pass and a complete
error-stop decode succeeds. publication_approved remains false.
No full-suite, new encode, OCR/pixel/clipping/equation inspection,
normal-speed/device playback, accessibility or speech-sync review claimed.
After adding the receipt/log, eight package tests pass in 0.096s;
final whitespace check passes.

Rechecked official https://ffmpeg.org/ffprobe.html and
https://ffmpeg.org/legal.html. Existing renderer and license caveats unchanged;
no new tool choice, dependency/lock change, asset, voice or commercial clearance.
Movie/captions/model/render sources, notebooks and research unchanged.
Next: Karin watches this exact complete copy once at normal speed, especially
49–61 s and 70–80 s, then records one concrete issue or cannot assess.
No technical decode blocker; actual intended-device playback and feedback
remain unverified. Human math/editorial/rights, accessibility, audio choice/
retiming, source-only adoption, parent reconciliation, authorized review
route and exact-version publication approval stay open. Nothing published,
merged, deployed or purchased; no account/sharing change, Open Notebook
deployment assumption, private/operator data or new automation.

## 1 December 2026 · evening, remove owner-only links from public handoffs

Source: live #4 head 1266548d374bb1a642b2ef9bbb069c8878e6aecf; fresh
exact-head codex/video-* worktree. Read main README, #1 README/AGENTS/
ROADMAP/source registry/FFT notebook, current video README/status, optional
review player and excerpt/verification sources, and open #1–4. Main/video
root instructions remain absent; #1–4 open/unmerged, #4 draft, feedback empty.
Continue existing codex/video-teaser-pacing / PR #4.

Found the same owner-only review-file URL in an older public excerpt note
and one historical PR entry. Removed both references, replacing them with
explicit separately-supplied-copy/no-public-download wording. No access
permission changed or public media route created. The excerpt SHA256,
technical evidence and all other PR text remain unchanged. Fetched the live
PR body after editing and verified exact equality to the intended one-link
replacement; reversing just that replacement recovers the previous body.

Files: fft-latency/SOURCE_ENDCARD_EXCERPT.md, test_package.py, this log;
external change only to that PR-body reference. Added a narrow literal
reference guard over 112 public Markdown/JSON/HTML files, excluding local
outputs, environments, dependencies and caches. Failure reports a path,
not the offending document text. This is NOT a complete secrets/privacy
certification, a history purge or a check of every repository/PR.

Validation from videos/: python3 -m unittest test_package
test_fft_source_endcard_media test_verify_source_ending -v;
18 tests pass in 0.120s, including unchanged excerpt source/caption/evidence
identities and input/no-overwrite guards. The expected overwrite-rejection
CLI message is a passing negative test. Final whitespace check passes.
No full-suite, new render/decode, frame/equation/clipping inspection,
normal-speed/device playback, accessibility or speech-sync review claimed.

Movie, captions, scene/model/render/verification code, archive evidence,
dependencies/lock, notebooks and research unchanged. No new tool/license
choice, asset, voice or commercial clearance. Next: intended-device playback
of the SAME full source-only copy, or a truthful access/identity blocker,
then one observed fix. Human math/editorial/rights, accessible playback,
audio choice/retiming, source-only adoption, parent reconciliation, authorized
review route and exact-version publication approval remain open. No technical
render blocker. Nothing published/merged/deployed/purchased; no account or
sharing change, private/operator data, Open Notebook assumption or automation.

## 1 December 2026 · carry review-access instructions into the PR entry

Source: live #4 head 7152f62bbabec1d02ad42761c727c358bfcaf2c0; fresh
exact-head codex/video-* worktree. Read main README, #1 README/AGENTS/
ROADMAP/source registry/FFT notebook, video README/status, verification and
handoff sources, and open #1–4. Main/video root instructions remain absent;
#1–4 open/unmerged, #4 draft with no combined feedback. Continue existing #4.

Found an actual propagation gap: the PR opening still pinned the older
23 November worksheet, bypassing the new access/not-checked/mismatch paths.
Update tracked PR_HANDOFF.md and the live #4 opening to one immutable source
snapshot (7152f62...), including those paths. No new movie or review request.
Preserved the entire historical PR suffix byte-for-byte; fetched the updated
live body and compared it exactly with the intended replacement.

Files: fft-latency/PR_HANDOFF.md, test_package.py and this status log;
only PR body metadata changed externally. Seven focused package tests pass
in 0.026s. New static guard checks one explicit source snapshot across all
six immutable links and the access/identity/nonapproval wording. All six
target paths exist at that named commit; this is not external access or
anchor/content validation. Final whitespace check passes. No full-suite rerun.

Movie/captions, scene/model/render code, descriptions/exercise text,
archived media evidence, dependency/lock, notebooks and research unchanged.
No new encode/decode, frame/equation/clipping, normal-speed/device playback,
audio synchronization, accessibility or rights approval. No renderer/license
choice, asset/voice, purchase, private link or sharing permission added.

Next: complete intended-device playback of the SAME source-only copy, or
record a truthful access/identity blocker; address one observed issue.
Human math/editorial/rights, accessible playback, audio choice/retiming,
source-only adoption, parent reconciliation, authorized review route and
exact-version publication approval remain open. No technical render blocker.
Nothing published/merged/deployed; no account/settings change, private or
operator data, Open Notebook deployment assumption or new automation.

## 30 November 2026 · evening, distinguish file access from playback evidence

Source: live PR #4 head 9d2d4c0f922007ea79026ef0943048414475f501;
fresh exact-head codex/video-* worktree. Read current main README/inventory,
#1 README/AGENTS/ROADMAP/source registry/FFT notebook, video README/status,
current source-only worksheet and sampled text comparison. Main/video lack
root AGENTS/ROADMAP. #1–4 remain open/unmerged; #4 draft, feedback empty.
Continue codex/video-teaser-pacing / PR #4; no new external PR stack.

Bounded handoff fix: the worksheet formerly requested an "Exact filename/hash"
without distinguishing the printed reference from a locally checked hash.
Now separate file access, filename and hash-check status; allow "not checked"
for nontechnical feedback without implying verification. Add file-unavailable
and copy-mismatch stop paths, no invented timestamps for access problems,
no substitution of an older movie/text for playback, and no private links,
local paths or account screenshots in public feedback. This does not assert
that a reviewer lacks access or create/grant a download route.

Files: fft-latency/SOURCE_PLAYBACK_REVIEW.md, test_package.py and this log.
Validation from videos/: python3 -m unittest test_package -v;
six tests pass in 0.027s. New guard checks the worksheet's reference identity,
separate access/checked/not-checked choices, retained nonapproval wording and
absence of private artifact links. Text contract only, not real-player or
live-access validation. Twenty-six relative link occurrences across video
README/worksheet resolve; external links, anchors and content not tested.
Final whitespace check passes. No full-suite rerun claimed.

Movie, captions, transcript, lesson/model/render code, archived evidence,
dependencies/lock, notebook and research unchanged. No render/decode, new
frame/equation/clipping inspection, human/device playback, accessibility,
speech-sync or licensing clearance. No new tool choice, asset or voice.

Next: obtain a complete intended-device pass on the SAME exact source-only
copy, or a truthful access/identity blocker, then address one observed issue.
Gates remain human math/editorial/rights, accessible playback, audio choice/
retiming, source-only adoption, parent reconciliation, authorized review route
and exact-version publication approval. No technical render blocker. Nothing
published, merged, purchased, deployed or shared; no account/settings change,
private/operator data, assumed Open Notebook deployment or new automation.

## 30 November 2026 · exact arithmetic reuse cross-check

Source: live PR #4 head cbb8289c1530a1b82ab9b64a7974793124e03e41;
fresh exact-head codex/video-* worktree. Read main README/inventory,
#1 README/AGENTS/ROADMAP/source registry/full FFT notebook, current video
README/status and open #1–4. Main/video lack root AGENTS/ROADMAP; #1–4
remain open/unmerged, #4 draft with no combined feedback. Continue existing
codex/video-teaser-pacing / PR #4, not a new external PR stack.

Bounded increment: one regression test independently reconstructs sequential
time accounting across 108 synthetic cases: three baselines, three Fourier
shares, three gains, and four overhead positions (zero, below break-even,
exactly break-even and above). Each case also multiplies ALL times by ten
and checks unchanged speedup/outcome and proportionally scaled times/saving.
216 evaluate calls; exact Fraction oracle does not call production metrics.
Input dictionaries stay unchanged. No defect found in the current evaluator;
this extends the guard for reuse beyond the two earlier hand-picked models.
It is not measured latency, a numerical-stability test or a learner study.

Files: test_overhead_check.py and this log only. Validation from videos/:
python3 -m unittest test_overhead_check -v: nine tests pass in 0.017s,
including the new 108-case grid. Generated overhead text --check and final
whitespace checks pass. Previous full-suite receipt remains historical;
no new full-suite, render/decode, frame/clipping/equation inspection,
device/normal-speed playback, accessibility or audio-sync evidence claimed.
Movie, renderer/models, captions, exercise wording, identities, dependencies/
lock, notebooks and research remain unchanged. No new candidate or variant.

Official Python Fraction docs and Pillow about/licensing context checked
30 November: https://docs.python.org/3/library/fractions.html and
https://pillow.readthedocs.io/en/stable/about.html. Existing pinned renderer
and build/font/codec caveats retained; no new tool/licensing choice, bundled
asset, voice, paid service or blanket commercial clearance.

Next: collect complete intended-device playback/text-equivalence feedback
on the SAME source-only review copy, then address one observed issue.
Exact blockers remain human math/editorial/rights, accessible playback,
audio choice/retiming, source-only adoption, parent reconciliation, authorized
review route and exact-version publication approval. No technical rendering
blocker. Nothing published, merged, deployed, purchased or shared; no account
change, private/operator data, assumed Open Notebook deployment or automation.

## 29 November 2026 · evening, keep the working status short

Source: live PR #4 head a2b5500c0f6dc8258888e26078f8956ec45e3c99;
fresh exact-head codex/video-* worktree. Read main/#1 README, #1
AGENTS/ROADMAP/source registry/full FFT notebook, video README/current
status and open #1–4. Root instructions/roadmap remain absent on main/video;
#1–4 remain open/unmerged, #4 draft with no feedback. Continue existing PR #4.

Moved all entries through 28 November verbatim to STATUS_ARCHIVE.md in the
same videos/ directory; today's integration receipt remains verbatim below.
Added reciprocal navigation and updated README's status pointer. This
separates current action from historical receipts, not a candidate change.
No old evidence/date refreshed, finding deleted or release gate cleared.
Working log reduced from 3,286 to 100 lines including this size receipt.

Validation: moved text is exactly 202,796 bytes, SHA256
7e8bf8c1e3d4c3f54b701222774c3c8641cb04033f5e090f2602610d6a8d7b1d.
Rejoining the unchanged retained receipt and archive payload recovers the
original log exactly. Five focused package tests pass in 0.031s;
local links/anchors and final whitespace checks pass.
The earlier full-suite receipt below remains historical; no new full-suite,
render/decode, frame/equation/clipping, human/device playback or speech-sync
review is implied. Movie, captions, code, dependencies/lock and research unchanged.

Files: STATUS.md, STATUS_ARCHIVE.md and README.md only; no new renderer,
licensing decision, asset/voice, paid service, private/operator data,
deployment/Open Notebook assumption, publishing, merge, account/sharing
change or new automation. Next: complete intended-device playback and human
text-equivalence feedback, then address one observed issue/release-design
recommendation. Exact blockers remain human math/editorial/rights,
accessible playback, audio choice/retiming, source-only adoption, parent
reconciliation, authorized review route and exact-version publication
approval. No technical render blocker.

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

Earlier dated entries continue in the [archive](STATUS_ARCHIVE.md).
