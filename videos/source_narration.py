"""Generate a source-only rehearsal sheet; no audio or caption synchronization."""
import argparse
import json
import math
import re
from pathlib import Path

from descriptive_transcript import load, cues

ROOT = Path(__file__).resolve().parent
DATA = ROOT/'fft-latency/source-narration.json'
OUTPUT = ROOT/'fft-latency/SOURCE_NARRATION.md'


def spoken_words(speech):
    """Count this English draft only after checking the whole input alphabet.

    Do not silently discard digits, equation symbols or unsupported Unicode
    and then report a misleadingly low mechanical rate. This is not a
    pronunciation expander or a mathematical/content validator.
    """
    if not isinstance(speech,str) or not re.fullmatch(r"[A-Za-z ,.;:!?'\-]+",speech):
        raise ValueError('Use spelled-out English speech: ASCII letters, spaces and '
                         'basic punctuation only; expand numbers and symbols explicitly')
    words = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?",speech)
    if not words:
        raise ValueError('Speech needs at least one spoken word')
    return words


def validate(data, lesson, report):
    if (data['status'] != 'unrecorded source-only rehearsal option'
            or data['publication_approved'] is not False
            or data['audio_recorded'] is not False
            or data['movie_sha256'] != report['sha256']
            or report['publication_approved'] is not False
            or report['media']['audio_streams'] != 0):
        raise ValueError('Only the exact unapproved silent source-only copy is supported')
    windows = [c for scene in lesson['scenes'] for c in cues(scene)]
    if [(c['start'], c['end']) for c in data['cues']] != [(a,b) for a,b,_ in windows]:
        raise ValueError('Rehearsal windows must match all current caption windows')
    rows = []
    for cue, (_,_,caption) in zip(data['cues'], windows):
        speech = cue['speech']
        count = len(spoken_words(speech))
        pause = cue['pause_seconds']
        duration = cue['end']-cue['start']
        if (isinstance(pause,bool) or not isinstance(pause,(int,float))
                or not math.isfinite(pause) or not 0 <= pause < duration):
            raise ValueError('Invalid planned pause')
        rate = 60*count/(duration-pause)
        if not count or rate > 160:
            raise ValueError('Exceeded draft mechanical budget, not a speech standard')
        rows.append(dict(cue, caption=caption, words=count, rate=rate))
    return rows


def document(data, lesson, report):
    rows = validate(data,lesson,report)
    lines = ['# Source-only FFT pilot · optional human recording sheet','',
        '4 December 2026. **UNRECORDED OPTION — not a soundtrack decision, aligned captions or publication approval.**','',
        f"Reference movie: `{report['filename']}` · 80 seconds · silent. SHA-256: `{data['movie_sha256']}`.",
        f"Source baseline: `{data['source_commit']}`. No movie bytes are needed to generate this text sheet; its identity comes from the pinned repository manifest, not a fresh local movie check.",'',
        'Use this only if authorized human narration is chosen for the source-only route. '
        'The older [recording brief](NARRATION_BRIEF.md) and [script](NARRATION_SCRIPT.md) '
        'target frozen v7 and a destination-neutral ending; do not substitute them for this sheet. '
        'Neither option is adopted. No specific narrator or voice rights are supplied.','',
        '## Original spoken copy against the current silent reading track','',
        'Windows and trailing pauses are rehearsal allocations, NOT observed speech times. '
        'The speech is deliberately not verbatim caption text. Do not lay it over the movie and '
        'label the existing VTT/SRT speech-aligned. Column association is for editorial comparison only.','',
        '| Target seconds | Current reading caption (not speech) | Proposed human speech | Trailing pause | Words / mechanical wpm |',
        '|---|---|---|---|---|']
    for r in rows:
        lines.append(f"| {r['start']:g}–{r['end']:g} | {r['caption']} | {r['speech']} | {r['pause_seconds']:g} s | {r['words']} / {r['rate']:.2f} |")
    count = sum(r['words'] for r in rows)
    pause = sum(r['pause_seconds'] for r in rows)
    lines += ['',f"Total: {count} words, {pause:g} s planned pauses; {count*60/80:.2f} mechanical words/minute across 80 s. Maximum cue: {max(r['rate'] for r in rows):.2f} wpm.",
        'Tokenizer keeps internal apostrophes and splits hyphenated words. '
        'The 160-wpm ceiling is only a draft planning budget, not measured duration, intelligibility, accessibility or comprehension.','',
        'Editor input rule (5 December 2026): speech must use spelled-out English with ASCII letters, '
        'spaces and basic punctuation (apostrophe, hyphen, comma, period, semicolon, colon, question/exclamation mark). '
        'Digits, equations, numeric shorthand and unsupported characters fail before counting instead of being silently skipped. '
        'This rule applies only to proposed speech, not the unchanged reading captions or time fields. '
        'It is not automatic pronunciation, acronym-duration estimation or mathematical/editorial validation. '
        'To support other languages or notation, deliberately extend the tokenizer and tests rather than strip characters.','',
        '## Directing and editorial checkpoints','',
        '- Speak naturally to one technically curious person. No creator imitation, synthetic placeholder voice, music, paid recording service or voice cloning.',
        '- Preserve the prediction pause. Say milliseconds and the decimal factors aloud; emphasize that only one step changes. Do not time-stretch a read to fit.',
        '- At 22–26 s, speech adds the accuracy/overhead assumptions while the reading caption only describes fixed other work. This is extra concurrent information: listen and inspect before choosing to keep it or retime the whole candidate.',
        '- At 49–61 s, make four distinct vocal resets. Complexity counts operations; stability concerns computation errors; latency covers the whole job; readiness requires separate deadline validation.',
        '- At 70–80 s, explicitly offer source code, not a running interactive lesson. Keep the no-live-lesson/no-real-grid-benchmark disclosure. This ending does not deploy anything or adopt the release route.','',
        'Assumptions remain sequential work, unchanged other work, unchanged accuracy and no added overhead. '
        'Synthetic accounting: 20 + 80 = 100 ms; 10 + 80 = 90 ms; 100/90 ≈ 1.11×; zero Fourier time leaves an ideal 1.25× ceiling. '
        'Concept path: Fourier methods → algorithm/component cost → whole-workload latency. System readiness is a separately validated application question.','',
        '## Recording handoff — only after an audio decision','',
        'Obtain an authorized, consented human read with an existing recording method. Log actual words, breaths and cue boundaries; listen for intelligibility. '
        'Then transcribe the actual take, align new captions and retime visuals if necessary as one separate candidate with a new identity. '
        'Inspect complete playback and numeric/category transitions, including 21 s, 43 s and 44.5 s. '
        'No audio exists here: speech/caption synchronization is not applicable, not passed. No new render, frame or clipping inspection was performed for unchanged pixels.','',
        'Human math/editorial/rights, intended-device and accessible playback, source-only adoption, '
        'parent-PR reconciliation and explicit exact-version publication approval remain open. The silent route remains an option.','',
        '## Sources, provenance and reproduction','',
        'Original Math in Context text, adapted from the project rehearsal script and pinned source-only captions; no podcast/creator quotations, clips or distinctive assets. '
        '[FFTW authors’ accuracy notes](https://fftw.org/accuracy/comments.html) inform the error/runtime distinction, not the synthetic timings. '
        '[Python JSON docs](https://docs.python.org/3/library/json.html) and [license](https://docs.python.org/3/license.html) checked 4 December 2026. '
        'Standard-library text generation only; existing renderer, dependency lock and external tool/font licensing caveats remain unchanged. No blanket commercial rights clearance.','',
        'From `videos/`: `uv run --locked python source_narration.py --check`; '
        '`uv run --locked python -m unittest test_source_narration test_descriptive_transcript -v`. '
        'After deliberately editing `source-narration.json`, regenerate only this sheet with `uv run --locked python source_narration.py --write`. '
        'Pins are checked by the existing descriptive-transcript loader. Checks do not record audio, validate actual timing, render media, or approve release.','']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--check',action='store_true')
    group.add_argument('--write',action='store_true')
    args = parser.parse_args()
    _,lesson,report,_ = load()
    expected = document(json.loads(DATA.read_text()),lesson,report)
    if args.write:
        OUTPUT.write_text(expected)
    elif OUTPUT.read_text() != expected:
        raise SystemExit('Generated source-only rehearsal sheet is stale')
    print('Source-only rehearsal text checked; no audio, sync or approval implied.')


if __name__ == '__main__':
    main()
