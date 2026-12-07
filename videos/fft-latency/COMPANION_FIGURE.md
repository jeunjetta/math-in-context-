# Original companion illustration · unadopted draft

7 December 2026. Source baseline `de897b0902ffdc9385ddd5ed788040d14a8b2b62`.
This supports the unpublished source-only article, not a new video cut,
thumbnail replacement, adopted release route or approved publication asset.

![Two bars on the same scale: 20 ms Fourier plus 80 ms other work equals 100 ms before; 10 ms Fourier plus the same 80 ms equals 90 ms after. The saving is 10 ms, or 10% less elapsed time; overall speedup is about 1.11×, not 2×. Sequential, same-accuracy, no-added-overhead synthetic example, not grid evidence.](companion-figure/figure-1280.png)

## Half-size inspection copy

![The same draft at 640×360, with unchanged bar proportions and assumptions.](companion-figure/figure-640.png)

The same time scale is used for both bars: 10 pixels per synthetic millisecond.
Their exact Fourier/other widths are 200/800 and 100/800 pixels. Text labels
supplement color; the unchanged work is visibly the same length. Bar lengths
are elapsed work, not operation counts or measured physical telemetry.
The image distinguishes saved-time fraction `(100-90)/100=10%` from
speedup `100/90≈1.11×`. It does not assert “10% faster.”

[Full alt text](companion-figure/alt.txt) and editable
[copy](companion-figure.json) are separate from the renderer. Numbers come
from the existing pinned resolved lesson and exact shared timing model;
the alt text is generated from those same values. The source-only article
contains the image after its numerical answer, preserving the opening
prediction question. No illustration is added to the movie or source cards.

## Reproduce and validate

From `videos/`, choose a NEW output folder:

```sh
uv sync --locked
uv run --locked python companion_figure.py --out out/companion-figure-new
uv run --locked python -m unittest test_companion_figure test_source_companion test_package -v
```

Existing output folders are refused; input pins/fit checks run before creating
one. The renderer rejects off-integer pixel proportions and text overflow
rather than silently rounding bar lengths or shrinking text. The
[report](companion-figure/report.json) records source/copy/font/output hashes,
model identity, exact geometry and actual glyph bounds. The current report
is reproducible on this font/Pillow environment; cross-machine byte identity
is not asserted. Output tests compare both PNGs, alt text and report exactly.

8 December guard update (baseline `7e53d578bf89b27664418099236d5b8ed56a1cff`):
this design's heading and alt text explicitly describe HALVING. The lower-level
geometry, copy resolver and renderer now reject any `kernel_speedup` other
than 2, before resolving copy, allocating pixels or creating export folders.
A 1.25× in-memory fixture previously drew 20→16 ms Fourier work and a
96 ms total under the false “Half the Fourier time” heading. The current
pinned 2× example was never affected. New regressions cover 1.25×, 1.6×
and 4× rejection and no-output behavior. This is a narrow design contract,
not a restriction on the wider Amdahl model. To teach another gain, review
the heading, alt text and design together before deliberately extending it.

Both committed PNGs and `alt.txt` remain byte-for-byte unchanged. Only the
report's source baseline and renderer-source digest were refreshed to record
the guarded generator; output hashes, layout, font evidence and model remain
the same. Fresh output was written to a new ignored test folder, compared
exactly with the existing artwork, and did not replace a reviewed image.
No new visual inspection, publishing-surface test or approval is implied.

Inspected the full 1280×720 and 640×360 PNGs on 7 December: both totals,
component labels, approximation sign, percent wording and assumptions are
visible without clipping in these samples. The narrow after-label originally
failed the fit guard; its horizontal inset was corrected without shortening
copy, changing proportions or reducing type. Minimum full-size font is 24 px,
nominally 12 px at half size: small footnotes still need intended-device
review. No Substack preview, assistive-tech test or accessibility certification.

## Provenance and licensing scope

Original rectangles/text drawn locally with existing locked Pillow 12.3.0;
system DejaVu Sans regular/bold rasterized, no font binary bundled. Reuses
the project's palette/font accessor and exact model, not any creator footage,
paper figure, stock art, screenshot, voice, logo, telemetry or private material.
Official [Pillow drawing documentation](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html),
[Pillow MIT-CMU licensing](https://pillow.readthedocs.io/en/stable/about.html)
and [DejaVu font terms](https://dejavu-fonts.github.io/License.html) checked
7 December 2026. Current Pillow docs describe 13.0.0; tested code retains
12.3.0 and the existing lockfile. No new dependency, renderer choice, font
distribution, purchase, paid service or blanket commercial-rights clearance.

No movie read, encoded, decoded or changed; no frame timing, audio/caption
synchronization or playback evidence follows from a static image. Next:
review article/image/alt text together on the intended publishing surface.
Human math/editorial/rights and device/accessibility review, audio/route
choice, parent/package reconciliation, approved video destination and explicit
separate video/post publication permissions remain open. No upload or post.
