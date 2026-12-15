# Four encoded caption samples

25 November 2026 (Sydney), source baseline
`053c1cacd2a9a0de25626ce41d7543fef59c35ef`, PR #4.
One narrow diagnostic of the unchanged source-only review copy, not another
movie or a readability/accessibility approval.

## What was measured

The movie snapshot is checked against SHA-256
`790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e`
and 732,406 bytes before decoding. The exact same in-memory bytes feed
FFmpeg, avoiding a hash/path replacement race. The existing source-color
audit also checks all twelve archived rendering-source hashes and the
resolved lesson/caption identities. Existing render evidence stays immutable.

Decode frames 1212, 1284, 1356 and 1428 (24 fps) to RGB with system FFmpeg
7.1.5. For each matching original source frame, crop only x=80..1199,
y=590..681. Make masks of exact source foreground `#f4f7fc` and caption
background `#0a111c`, then erode each with a 3x3 minimum filter. At those
source-defined locations measure the DECODED pixels, not the source colors.
Apply the existing sRGB luminance function; divide minimum foreground
luminance + .05 by maximum background luminance + .05. These independent
extrema form a conservative diagnostic of the selected cores, not adjacent
pixel pairs, a complete stroke measurement or a normative conformance test.

| Time | Focus | Selected foreground pixels | Core ratio |
|---|---|---:|---:|
| 50.5 s | Complexity | 108 | 15.883:1 |
| 53.5 s | Stability | 121 | 14.978:1 |
| 56.5 s | Latency | 120 | 14.898:1 |
| 59.5 s | Readiness | 121 | 15.828:1 |

The intended solid source pair is 17.621:1. Compression changes decoded
values, but this sample does not indicate a solid-core contrast defect
warranting a color change. Only 108–121 foreground pixels survive the mask
per frame: **do not extrapolate this result to every glyph or thin stroke**.
Antialias edges and glyphs without 3x3 solid interiors are excluded.
The [machine-readable result](encoded-caption-report.json) records counts,
extrema, decoded RGB hashes, source/script/font identity and decoder command.

Inspected the four-row 640-wide decoded sheet and full-size 53.5 s stability
frame. No caption clipping or wrong highlighted category was observed in
those samples. Footer remains small; concurrent heading/card/caption load
still requires intended-device normal-speed review. This section contains
no equations; no new equation-scene review is claimed. No full playback,
new movie, audio or speech synchronization was performed.

## Reproduce

From `videos/`, using an existing exact movie at your own local path:

```sh
uv sync --locked
uv run --locked python -m unittest test_encoded_caption_audit test_contrast_audit -v
uv run --locked python encoded_caption_audit.py /path/to/fft-source-only-review.mp4 --out out/new-caption-audit
```

The output directory must not already exist. It receives four full PNGs,
a 640-wide four-row sheet and report.json. PNGs remain local/ignored, not
additional media copies for release. Decoder/build differences may alter
RGB values: compare the recorded tool version rather than assuming byte
identity on another host. Unit tests cover eroded cores, source-versus-decoded
measurement, missing thin cores/geometry and wrong-file rejection before
decode/output. The first extraction attempt failed because filter commas
were not escaped; corrected before accepting any report. The original run
used deprecated Pillow getdata reads; the 9 December maintenance increment
replaced those reads without upgrading the retained 12.3.0 pin. See the
dated real-movie recheck below; the original receipt remains unchanged.

Official [Pillow drawing docs](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html),
[licence](https://pillow.readthedocs.io/en/stable/about.html),
[FFmpeg select docs](https://ffmpeg.org/ffmpeg-filters.html#select_002c-aselect)
and [build-dependent legal notes](https://ffmpeg.org/legal.html) checked today.
No dependency/lock changes or bundled fonts/encoder; existing system DejaVu
and external FFmpeg terms remain. No blanket commercial/codec clearance.
The [earlier source-color audit](CONTRAST_AUDIT.md) retains its W3C method
references; this diagnostic treats decoded RGB as sRGB, without color-managed
display validation. Streaming transcodes, other text regions, other frames,
reading comprehension and full WCAG conformance are outside scope.

Next: complete intended-device playback and record one specific observed
issue or release-design recommendation. Source-only adoption, independent
math/editorial/rights review, accessible playback, audio decision/retiming,
parent reconciliation and exact-version publication approval remain open.
No candidate/caption/package adoption, research changes or publishing.

## 10 December 2026 · real-movie recheck after pixel-read maintenance

Execution source baseline: `b385a3ec7f77d6424ff25e274a102c419d865707`,
draft PR #4. Recovered the existing 732,406-byte movie and verified the
reference SHA-256 above before extraction. The helper's in-memory snapshot
fed the same four-frame decoder command. All twelve archived rendering-source
hashes and resolved lesson/caption identities pass the existing loader.
No rerender, new movie, changed captions or route adoption.

Ran from `videos/` with a NEW ignored output folder:

```sh
uv sync --locked
uv run --locked python -W error::DeprecationWarning encoded_caption_audit.py /absolute/path/fft-source-only-review.mp4 --out out/caption-recheck-20261210
uv run --locked python -W error::DeprecationWarning -m unittest test_encoded_caption_audit test_contrast_audit test_source_only_review test_package -q
```

All 25 focused tests pass in 0.259 s. The actual four-frame extraction and
measurements also pass with deprecation warnings promoted to errors.
Python 3.12.16, pinned Pillow 12.3.0 and the SAME DejaVu font hash retained.
Current external decoder is **FFmpeg 7.1.6-0+deb13u1**, versus archived
7.1.5-0+deb13u1. An initial over-broad comparison correctly stopped on this
version-string mismatch. A corrected comparison records that tool difference
explicitly and checks the sample data separately; it does not erase it.

| Frame / time | Current core ratio | Current foreground / background core pixels | Comparison with archived sample |
|---|---:|---:|---|
| 1212 / 50.5 s | 15.88326341220159 | 108 / 89442 | Entire sample record identical |
| 1284 / 53.5 s | 14.977781653704623 | 121 / 88997 | Entire sample record identical |
| 1356 / 56.5 s | 14.897715745656306 | 120 / 89329 | Entire sample record identical |
| 1428 / 59.5 s | 15.828033856968153 | 121 / 89047 | Entire sample record identical |

“Entire sample” includes frame/time/caption, decoded full-frame RGB SHA-256,
both pixel counts, both luminance extrema and the unrounded ratio, compared
by exact dictionary equality to [the original receipt](encoded-caption-report.json).
It does NOT mean all 1,920 movie frames were compared, or that all FFmpeg
builds produce identical RGB. No whole-movie timing/decode verifier was rerun.

Current helper SHA-256:
`13dd6b04730b30c201f60ee12ced86f8d6f6e2c79241bf9d6d0a79d37087d43c`.
Generated local report SHA-256:
`bf4e82a50f20e6ed6d369c0fd90e9b39c0ccda27a88ac51ca04fba4aacdaf971`.
The helper's existing `source_commit` field still names its ORIGINAL
`053c1cacd2a9a0de25626ce41d7543fef59c35ef` reference baseline; it is
not the execution head. Use the explicit execution baseline and current
script hash in this section to identify this run. Neither the archived
report nor its original script hash was overwritten. New report/PNGs stay
under ignored `out/`; no private review-access links or movie bytes are added
to the public repository.

Inspected the newly decoded four-row 640-wide sheet and full 1280-wide frame
1284. No clipping or wrong active category was observed in these samples.
Small footer and concurrent reading load remain device-review issues.
These four midpoint stills do not establish normal-speed pacing, cue-cut
timing, equation-scene legibility, full playback, audio synchronization,
intended-device readability or accessibility conformance. No audio exists.

Official FFmpeg select and Pillow deprecation documentation rechecked
10 December; same method, pins and external tool/font licensing caveats.
No new renderer, dependency, source asset or commercial/codec clearance.
Next remains actual human/device review of the exact full copy. All existing
math/editorial/rights, audio/route, parent/package and publication gates stay open.

## 10 December 2026 · distinguish reference and execution provenance

Source baseline: `03397b5ac5bfba26bc4679e34486a62864b9641c`.
New helper reports rename the old hard-coded `source_commit` key to
`reference_source_commit`. Its unchanged value identifies the original
`053c1cacd2a9a0de25626ce41d7543fef59c35ef` audit reference, NOT the
current execution head. `script_sha256` continues to hash the helper bytes
actually used. Record the independently checked execution commit in the
accompanying production log; this helper does not inspect Git, verify a clean
worktree or supply a commit attestation. No new CLI argument is needed.

This is a report-field migration only: new consumers should use
`reference_source_commit`; historical receipts retain `source_commit` with
the historical meaning documented above. Do not rewrite old receipts or
infer that their commit field is the current head. Movie/source checks,
decoder command, pixel selection, measurement math, output files and
false-publication-approval flag are otherwise unchanged.

The new report-assembly regression uses explicitly SYNTHETIC movie bytes,
a mock decoder and a synthetic RGB image. It exercises the JSON receipt,
reference key, current script hash, false approval and existing-directory
no-overwrite guard. It does not validate any real MP4, new encoded samples
or actual playback. The first test attempt compared a Python tuple to its
JSON array directly; normalizing the returned report through JSON fixed
that test assertion before reproducing the old missing-key failure.
The corrected regression fails on the old report and passes with the rename.
The earlier real-movie recheck remains historical evidence for its own
named helper hash. No archived report, preview or movie is regenerated here.
