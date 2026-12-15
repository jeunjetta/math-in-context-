"""Narrow packaging drift guards, not a semantic or publication certifier."""
import json
import re
import unittest
from unittest.mock import patch

import render
import thumbnail
from lesson_model import context
from render import LESSON, ROOT


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.identity = json.loads((ROOT / "fft-latency/review-version.json").read_text())
        self.review = (ROOT / "fft-latency/REVIEW.md").read_text()
        self.article = (ROOT / "fft-latency/SUBSTACK_DRAFT.md").read_text()

    def test_current_handoffs_identify_same_candidate(self):
        identity = self.identity
        self.assertRegex(identity["renderer_source_commit"], r"^[0-9a-f]{40}$")
        self.assertRegex(identity["video_sha256"], r"^[0-9a-f]{64}$")
        self.assertEqual(identity["duration_seconds"], LESSON["duration"])
        self.assertEqual(identity["audio"], "silent")
        for document in (self.review, self.article):
            for key in ("label", "renderer_source_commit", "video_sha256"):
                self.assertIn(identity[key], document)
        # Historical logs/audits intentionally retain older hashes and labels.
        footer = self.review.split("## Release blockers / approval checklist", 1)[1]
        self.assertNotIn("Keep the v6 draft", footer)
        notes = self.article.split("## Editorial handoff", 1)[1]
        self.assertNotIn("existing v5 video", notes)

    def test_title_is_model_derived_and_explicit_about_fft(self):
        title = self.identity["title_template"].format_map(context(LESSON))
        actual = re.search(r"\*\*Candidate title:\*\* ([^\n]+)", self.review).group(1)
        self.assertEqual(actual, title)
        self.assertEqual(title, "2× faster FFT—but only 10 ms saved?")
        self.assertTrue(title.endswith("?"))
        copy = thumbnail.resolved_copy(LESSON)
        self.assertEqual(copy["hook"], "2× FASTER FFT.")
        self.assertTrue(copy["question"].endswith("?"))
        self.assertIn("Synthetic", copy["qualifier"])

    def test_full_review_file_is_identified_without_private_access_links(self):
        copy = json.loads((ROOT / "fft-latency/review-file.json").read_text())
        self.assertEqual(copy["video_sha256"], self.identity["video_sha256"])
        self.assertEqual(copy["duration_seconds"], self.identity["duration_seconds"])
        self.assertNotIn("url", copy)
        self.assertEqual(copy["file_name"], "fft-latency-draft.mp4")
        for marker in ("chatgpt.com/library", "libfile_"):
            self.assertNotIn(marker, json.dumps(copy))
            self.assertNotIn(marker, self.review)
        self.assertEqual(copy["observed_version"], "5")
        self.assertEqual(copy["size_bytes"], 669380)
        self.assertEqual(copy["frames_decoded"], copy["duration_seconds"] * 24)
        self.assertEqual(copy["audio_streams"], 0)
        self.assertIs(copy["full_decode_passed"], True)
        self.assertRegex(copy["verified_on_utc"], r"^\d{4}-\d{2}-\d{2}$")
        self.assertIn("recheck video_sha256", copy["limits"])
        for document in (self.review, (ROOT / "README.md").read_text()):
            self.assertIn("80-second", document)
            self.assertIn("Private review links", document)
        self.assertIn(copy["file_name"], self.review)
        self.assertIn("does not grant access", self.review)
        self.assertNotIn("from the accompanying ChatGPT message", self.review)
        # Offline guard only: no claim to authenticate a viewer, verify live access,
        # or replace the recorded byte/probe/decode audit.

    def test_description_article_and_source_card_credit_same_sources(self):
        readme = (ROOT / "README.md").read_text()
        self.assertEqual(len(self.identity["sources"]), 3)
        for source in self.identity["sources"]:
            self.assertTrue(source["role"])
            for document in (self.review, self.article, readme):
                self.assertIn(source["url"], document)
        # Actual renderer strings, not OCR or full semantic verification.
        with patch.object(render, "text", wraps=render.text) as drawn:
            render.render_frame(75)
        visible = "\n".join(call.args[2] for call in drawn.call_args_list)
        for name in ("FFTW accuracy notes", "linked Marimo derivation", "3Blue1Brown"):
            self.assertIn(name, visible)
        self.assertIn("videos/README.md", visible)

    def test_snapshot_does_not_clear_release_gates(self):
        self.assertIs(self.identity["publication_approved"], False)
        self.assertIn("NOT APPROVED FOR PUBLICATION", self.article)
        self.assertIn("not approved for publication", self.review)
        for document in (self.review, self.article):
            self.assertIn("ADD_VERIFIED_LESSON_URL_BEFORE_PUBLICATION", document)
            self.assertNotIn("- [x]", document)
        self.assertIn("ADD_APPROVED_VIDEO_URL_BEFORE_PUBLICATION", self.article)
        self.assertIn("not evidence for the invented timing numbers", self.review)

    def test_source_playback_separates_access_identity_and_observation(self):
        sheet = (ROOT / "fft-latency/SOURCE_PLAYBACK_REVIEW.md").read_text()
        identity = json.loads((ROOT / "fft-latency/source-only-review/render-report.json").read_text())
        self.assertIn(identity['sha256'], sheet)
        for phrase in ('reference hash', 'not checked', 'file unavailable',
                       'copy mismatch', 'No timestamp is needed for an access problem',
                       'Entire 0–80 s watched at normal speed: yes/no',
                       'Recommendations do not authorize publication'):
            self.assertIn(phrase, sheet)
        self.assertNotIn('> Exact filename/hash:', sheet)
        for private_marker in ('chatgpt.com/library', 'libfile_', 'file://'):
            self.assertNotIn(private_marker, sheet)
        # Text contract only: not live access, hash acceptance, playback or approval.

    def test_pr_entry_links_one_explicit_snapshot_and_preserves_access_limits(self):
        entry = (ROOT / "fft-latency/PR_HANDOFF.md").read_text()
        baseline = re.search(r'Summary source baseline: `([0-9a-f]{40})`', entry).group(1)
        refs = re.findall(r'https://github.com/jeunjetta/math-in-context-/blob/([0-9a-f]{40})/', entry)
        self.assertGreaterEqual(len(refs), 6)
        self.assertEqual(set(refs), {baseline})
        self.assertIn(f'/blob/{baseline}/videos/fft-latency/SOURCE_PLAYBACK_REVIEW.md', entry)
        for phrase in ('not checked', 'file unavailable', 'copy mismatch',
                       'not a local verification result', 'not approved for publication'):
            # Markdown line wrapping must not change the response choices.
            self.assertIn(phrase, ' '.join(entry.split()))
        for private_marker in ('chatgpt.com/library', 'libfile_', 'file://'):
            self.assertNotIn(private_marker, entry)
        # Static consistency, not a live-PR/body, link-access or playback test.

    def test_public_documents_do_not_embed_owner_only_review_links(self):
        private = re.compile(r'https?://chatgpt\.com/library\b|oai-library://|\blibfile[_-][A-Za-z0-9_-]+')
        checked = 0
        for path in ROOT.rglob('*'):
            relative = path.relative_to(ROOT)
            if (path.suffix not in {'.md', '.json', '.html'}
                    or set(relative.parts) & {'out', '.venv', '__pycache__', 'node_modules', '.git'}):
                continue
            with self.subTest(path=str(relative)):
                self.assertFalse(bool(private.search(path.read_text())),
                                 'Owner-only review reference found; inspect locally')
            checked += 1
        self.assertGreater(checked, 0)
        excerpt = (ROOT / 'fft-latency/SOURCE_ENDCARD_EXCERPT.md').read_text()
        report = json.loads((ROOT / 'fft-latency/source-ending-excerpt/render-report.json').read_text())
        self.assertIn(report['sha256'], excerpt)
        self.assertIn('no download', excerpt)
        # Narrow literal scan only: no secrets certification or live-access check.


if __name__ == "__main__":
    unittest.main()
