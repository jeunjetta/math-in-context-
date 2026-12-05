# Encoded motion landmarks · six static samples

3 December 2026. **Assistant visual check only, not complete playback,
intended-device readability, accessibility or publication approval.**

Source: live PR #4 head `86b1abd069ee89cd43b0365cb67bfa649a4a7c9b`.
The SAME 80-second silent source-only draft is unchanged. This adds the
immediately preceding frame at the two bar-settling boundaries to the
earlier [16-sample text comparison](TRANSCRIPT_VISUAL_CHECK.md), and examines
the ceiling equation reveal in the bar/label region. It does not repeat
the caption-region comparison as new speech-sync evidence.

## Exact input and inspectable evidence

- Movie SHA-256: `790584a85d73529c882106a0202a26fbdd512018433441d8088f5ad069dbeb5e`;
  732,406 bytes, 1280×720, 24 fps, 1,920 frames, 80 seconds, no audio.
- Before sampling, the exact-copy verifier passed: pinned manifest, matching
  captions/resolved lesson, all twelve render-source identities, all frame
  timestamps and complete error-stop decode. Inputs/evidence were checked
  again before the successful sample receipt was written.
- [Machine-readable receipt](motion-landmarks/report.json) records frame
  numbers, exact rational seconds, crops, individual native-PNG hashes,
  sheet/source/font hashes and actual tool versions. The six full-size PNGs
  are generated locally; they are not bundled in the repository.
- [Unscaled crop sheet](motion-landmarks/motion-landmarks.png), 1156×1742:
  original decoded pixels, no resizing or replacement text inside the crops.
  White labels outside the crops identify zero-based frame numbers.

![Six original decoded crop samples, paired before and at each landmark](motion-landmarks/motion-landmarks.png)

## Observations, not unseen-frame claims

| Pair (zero-based frames) | Inspected encoded state |
|---|---|
| 503 / 504, immediately before / at 21 s | Transition wording and endpoint arrow `→ 90 ms` switch to AFTER and `90 ms`. The fixed other-work segment remains visible; model assumptions are present in both crops. |
| 1031 / 1032, immediately before / at 43 s | Transition/endpoint `→ 80 ms` switches to IDEAL LIMIT and `80 ms`; the explanatory line changes to “80 ms of other work remains.” |
| 1067 / 1068, immediately before / at 44.5 s | The settled 80 ms state persists; the hold note is replaced by `100 / 80 = 1.25× maximum`. The equation is not visible in the preceding sampled frame. |

No clipping or unreadable equation symbols were observed in these native
crop samples. This does not establish comfortable tablet reading or pacing.
The eased bar already looks settled in the immediately preceding frames
at pixel resolution; do not infer an exact millisecond operand or premature
physical completion from a rounded raster width. The transition arrows
continue to identify endpoint results until the intended label boundary.

This confirms three sampled encoded boundary states only. It does not prove
all intervening motion, every caption hold, full text equivalence, cognitive
reading load or understanding. Source/model tests still carry the exact
100→90 ms arithmetic and assumptions; image inspection is not that proof.
No operational grid measurement, algorithm/stability/readiness claim or new
research conclusion is added.

## Reproduce with the existing movie

From `videos/`, use a NEW output directory:

```sh
uv sync --locked
uv run --locked python -m unittest test_motion_landmark_samples test_verify_source_review test_package -v
uv run --locked python motion_landmark_samples.py /absolute/path/fft-source-only-review.mp4 --out out/motion-check-new
```

The sampler derives 21, 43 and 44.5 s from the pinned lesson and rejects a
non-frame boundary. It decodes verified immutable movie bytes, requires six
native RGB samples, and refuses any existing output directory. A failed run
can leave partial output; it does not write a successful receipt. Existing
receipts/movies are never replaced. The archived PNG is evidence, not a new
video, source template or release candidate. Helpers/tests do not approve it.

Final evidence uses locked Pillow 12.3.0, Python 3.12.16 and external
FFmpeg/FFprobe 7.1.5-0+deb13u1. A preliminary unlocked sheet used Pillow 13;
it is not the archived receipt. The final locked extraction was independently
run into a new directory and its sheet viewed again. No dependency/lock or
movie-renderer change. System DejaVu Sans only labels the sheet; no font or
encoder is bundled, no new asset rights or commercial clearance is claimed.

Official [FFmpeg select documentation](https://ffmpeg.org/ffmpeg-filters.html#select_002c-aselect)
and [legal guidance](https://ffmpeg.org/legal.html) checked 3 December 2026.
Existing external-build/font/codec licensing caveats remain. All graphics
come from this project's synthetic draft; no third-party footage or voice.

Next: keep this movie unchanged on the sampled evidence, obtain one complete
intended-device pass using the [worksheet](SOURCE_PLAYBACK_REVIEW.md), and
address one observed issue. Human math/editorial/rights, accessible playback,
audio choice/retiming, source-only adoption, parent reconciliation and
exact-version publication approval remain open. Speech sync is not applicable
to this silent file, not passed. No deployment, account change or publishing.
