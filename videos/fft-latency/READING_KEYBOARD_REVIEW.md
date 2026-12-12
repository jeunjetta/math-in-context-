# Offline transcript · keyboard review

13 December 2026. **Draft test worksheet, not a completed accessibility review.**

Use the [descriptive HTML](DESCRIPTIVE_TRANSCRIPT.html), not the movie or
GitHub's source-code viewer. Reference source snapshot:
`88ea47e4824b46413e0f1b08295d15e4259d8bd4`.
File: `DESCRIPTIVE_TRANSCRIPT.html` · 11,489 UTF-8 bytes.
SHA-256: `71395f86588094219fef37458882a47c562c63373826ba3b2712d6c5e7351855`.
The printed hash is a reference, not proof that a downloaded copy matches.

This text companion describes the existing silent 80-second source-only
review movie. It does not play that movie or complete its
[playback worksheet](SOURCE_PLAYBACK_REVIEW.md). Scene links navigate text.

## Attempt recorded here

**Cannot assess — browser URL policy.** A byte-identical copy was prepared
in the documented shared directory; its hash matched the reference above.
The available cloud browser rejected local-file navigation before loading
the document: only HTTP/HTTPS protocols are permitted. No page, focus state,
screenshot, reflow or keyboard result was obtained. This is an environment
restriction, not an observed defect in the HTML. No server, alternate URL
scheme, browser-security change or permission workaround was attempted.

## Test in a permitted existing browser

Do not change organizational/browser security settings to run this test.
If local HTML cannot open, or it only displays source, record **cannot assess**.
No installation, hosting, account or movie access is required for this file.

1. Open the local HTML where permitted. Record browser/version, device and
   date. If the copy hash was not actually checked, mark it **not checked**;
   a checked mismatch means stop and report **copy mismatch**.
2. With focus in the page, use Tab to reach the visible **Skip to reading text**
   link. Record whether it is the first page control and has a visible focus
   indicator. Do not count browser-toolbar controls as page controls.
3. Press Enter. Check that the reading region begins at **Assumptions and
   persistent labels** and that its focus outline is visible. Record the actual
   result; scrolling alone does not establish keyboard focus or screen-reader
   reading position.
4. Press Tab again. The first interactive item inside that reading region is
   **Synthetic notebook source** near its end; a long jump past noninteractive
   reading text is expected. Do not activate that external link. Shift-Tab
   back and record where focus lands. The main region has negative tabindex,
   so it is not designed as a permanent ordinary Tab stop. Record unexpected
   behavior rather than silently adding mouse clicks to obtain a pass.

Result template (all fields intentionally unanswered):

```text
Copy hash: not checked / matched / mismatch
Browser/version, device, date:
First page-control focus:
Enter result and visible outline:
Next Tab destination:
Shift-Tab destination:
Outcome: keep / one specific fix / cannot assess
Observation:
```

This narrow keyboard sequence does not assess zoom/reflow, assistive technology,
text/video equivalence, whole-film comprehension, intended-device playback,
rights or mathematical/editorial review. A recommendation is not publication
approval. All release gates remain open.

Method: [W3C G1 skip-link technique](https://www.w3.org/WAI/WCAG22/Techniques/general/G1),
checked 13 December 2026. It calls for observing actual focus movement; source
markup and unit tests alone do not establish that result.
