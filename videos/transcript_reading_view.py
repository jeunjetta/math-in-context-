"""Static reading view of pinned descriptive text; no media or approval."""
import argparse
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

import descriptive_transcript as source

OUTPUT = source.FOLDER/'DESCRIPTIVE_TRANSCRIPT.html'


def link(label, url):
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or not parsed.netloc or parsed.username or parsed.password:
        raise ValueError('Expected a public HTTPS source link')
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def document(spec, lesson, report, ending):
    source.validate(spec, lesson, report)
    p = lambda text: '<p>'+escape(text)+'</p>'
    lines = ['<!doctype html>', '<html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; '
        'style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'">',
        '<title>FFT latency · draft descriptive reading view</title>',
        '<style>',
        ':root{font:125%/1.6 system-ui,sans-serif;color:#152334;background:#fff}',
        '*{box-sizing:border-box}body{max-width:70ch;margin:auto;padding:1rem;overflow-wrap:anywhere}',
        'h1{font-size:1.65rem;line-height:1.25}h2{font-size:1.3rem;line-height:1.35}',
        'section{border-top:1px solid #52677b;margin-top:2rem;padding-top:1rem}',
        'a{color:#0645ad;text-underline-offset:.15em}a:focus-visible{outline:3px solid #152334}',
        'main:focus{outline:3px solid #152334;outline-offset:.25rem}',
        'li{margin-block:.75rem}ul,ol{padding-inline-start:1.5rem}',
        '@media print{body{max-width:none}nav{display:none}section{break-inside:auto}}',
        '</style></head><body>', '<a href="#main">Skip to reading text</a>',
        '<header><h1>FFT and whole-workload latency</h1>',
        p('Draft descriptive text alternative · unadopted and not approved for publication.'),
        p('The reference video is silent. This combines its caption reading track and '
          'visual descriptions; it is not speech, an audio recording or a replacement playback review. '
          'Scene links move within this text, not within a movie. Read at your own pace.'),
        p('This file needs no script, font download, media file or server. Source links leave '
          'the file only if you choose them. No accessibility certification or device test is implied.'),
        p('Reference file: '+report['filename']+' · 80 seconds. SHA-256: '+report['sha256']),
        p('Descriptive-source baseline: '+spec['source_commit']+'. Movie and captions unchanged.'),
        '</header>', '<nav aria-label="Scene index"><h2>Scene index</h2><ol>']
    for n, scene in enumerate(lesson['scenes'], 1):
        label=f"{scene['start']:g}–{scene['end']:g} seconds · {scene['heading']}"
        lines.append(f'<li><a href="#scene-{n}">{escape(label)}</a></li>')
    lines += ['</ol></nav>', '<main id="main" tabindex="-1">', '<h2>Assumptions and persistent labels</h2>',
        p('; '.join(lesson['assumptions'])+'. All times are synthetic milliseconds, not grid telemetry. '
          'The early scenes carry a VISUAL DRAFT marker and a synthetic/no-telemetry footer. '
          'An advancing bottom line indicates elapsed video progress, not measured workload latency. '
          'The ending instead labels the example SYNTHETIC · NOT A BENCHMARK.')]
    for n, (visual, scene) in enumerate(zip(spec['scenes'], lesson['scenes']), 1):
        lines += [f'<section id="scene-{n}" aria-labelledby="heading-{n}">',
            f'<h2 id="heading-{n}">{scene["start"]:g}–{scene["end"]:g} seconds · '
            +escape(scene['heading'])+'</h2>',
            p('Visual description: '+visual['visual_description']),
            p('On-screen caption track (not speech):'), '<ul>']
        for i, (start, end, text) in enumerate(source.cues(scene)):
            lines.append(f'<li data-start="{start:g}" data-end="{end:g}">'
                         +escape(f'{start:g}–{end:g} s: {text}'))
            if 'cards' in scene:
                card=scene['cards'][i]
                lines.append(p('Active panel: '+card['title']+' — '+card['description']+'.'))
            lines.append('</li>')
        lines += ['</ul></section>']
    lines += ['<section aria-labelledby="sources"><h2 id="sources">Sources and review limits</h2><ul>',
        '<li>'+link('Synthetic notebook source', ending['notebook']['url'])
        +': public Python/Marimo code, not a deployed lesson.</li>',
        '<li>'+link('FFTW authors’ numerical-accuracy context', ending['accuracy_context_url'])
        +': not validation of the hypothetical timings.</li>',
        '<li>'+link('3Blue1Brown Fourier lesson', 'https://www.3blue1brown.com/lessons/fourier-transforms/')
        +': educational inspiration, no reused visuals or clips.</li>', '</ul>',
        p('Human text/visual-equivalence, editorial and assistive-technology review remain open, '
          'alongside intended-device playback, source-only adoption, rights/audio decisions and '
          'exact-version publication approval. No review gate is cleared by generating this view.'),
        p('Original data stays in descriptive-transcript.json and the pinned resolved lesson. '
          'This view is generated, not separately edited lesson copy. The Markdown alternative '
          'and playback worksheet remain in the repository; this standalone file has no movie access route.'),
        '<p>Method references (checked 2 December 2026): '
        +link('W3C WAI transcripts', 'https://www.w3.org/WAI/media/av/transcripts/')+' and '
        +link('W3C reflow guidance', 'https://www.w3.org/WAI/WCAG22/Understanding/reflow.html')
        +'. These inform design, not a conformance determination.</p>',
        '</section></main></body></html>', '']
    return '\n'.join(lines)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--check',action='store_true')
    group.add_argument('--write',action='store_true')
    args=parser.parse_args()
    expected=document(*source.load())
    if args.check:
        if OUTPUT.read_text(encoding='utf-8') != expected:
            raise SystemExit('Reading view drift; inspect source before regenerating')
    else:
        OUTPUT.write_text(expected,encoding='utf-8')
    print('Pinned-source reading view checked/generated; browser reflow, visual equivalence '
          'and accessibility remain unverified. No movie, speech or approval created.')


if __name__=='__main__':
    main()
