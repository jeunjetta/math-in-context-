"""Derive a frame-exact source timeline, not decoded-media or speech evidence."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path

from descriptive_transcript import load, MANIFEST_SHA

ROOT = Path(__file__).resolve().parent
FOLDER = ROOT/'fft-latency'
BASELINE = '862acc7babd48cf695c19a63d2f8111098185f7e'
JSON_PATH = FOLDER/'source-edit-map.json'
DOC_PATH = FOLDER/'SOURCE_EDIT_MAP.md'


def seconds(value):
    if isinstance(value,bool) or not isinstance(value,(int,float,Fraction)):
        raise ValueError('Timeline values must be finite numeric seconds')
    if isinstance(value,float) and not math.isfinite(value):
        raise ValueError('Timeline values must be finite numeric seconds')
    return value if isinstance(value,Fraction) else Fraction(str(value))


def frame_at(value,fps):
    if type(fps) is not int or fps<=0:
        raise ValueError('Frame rate must be a positive integer')
    t = seconds(value)
    n = t*fps
    if t<0 or n.denominator!=1:
        raise ValueError('Boundary must be nonnegative and exactly on the frame grid')
    return int(n)


def build(lesson,report):
    fps = lesson['fps']
    total = frame_at(lesson['duration'],fps)
    if (fps!=24 or total!=1920 or report['publication_approved'] is not False
            or report['media']['fps']!=fps or report['media']['frames']!=total
            or report['media']['audio_streams']!=0):
        raise ValueError('Only the existing unapproved 80-second silent copy is supported')
    scenes=[];rows=[];markers=[];end=Fraction(0);seen=set()
    for scene in lesson['scenes']:
        a,b=seconds(scene['start']),seconds(scene['end'])
        if a!=end or b<=a or scene['id'] in seen or not scene['captions']:
            raise ValueError('Scenes must be unique, contiguous and nonempty')
        seen.add(scene['id']);end=b
        cards=scene.get('cards')
        if cards is not None and len(cards)!=len(scene['captions']):
            raise ValueError('Active panels must correspond one-to-one with cues')
        scenes.append(dict(id=scene['id'],heading=scene['heading'],
                           start_frame=frame_at(a,fps),end_frame_exclusive=frame_at(b,fps)))
        step=(b-a)/len(scene['captions'])
        for i,caption in enumerate(scene['captions']):
            first,last=frame_at(a+i*step,fps),frame_at(a+(i+1)*step,fps)
            if first>=last or not isinstance(caption,str) or not caption.strip():
                raise ValueError('Every cue needs positive frames and caption text')
            rows.append(dict(cue=len(rows)+1,scene_id=scene['id'],
                             start_frame=first,end_frame_exclusive=last,
                             caption=caption,active_panel=cards[i]['title'] if cards else None))
        if 'transition_seconds' in scene:
            settle=a+seconds(scene['transition_seconds'])
            if not a<settle<b:
                raise ValueError('Transition marker must lie inside its scene')
            markers.append(dict(scene_id=scene['id'],event='bar transition ends',
                                frame=frame_at(settle,fps)))
        if scene['id']=='ceiling':
            if len(scene['captions'])!=2:
                raise ValueError('Archived ceiling renderer expects two cues')
            markers.append(dict(scene_id=scene['id'],event='ceiling equation appears',
                                frame=frame_at(a+step,fps)))
    if frame_at(end,fps)!=total:
        raise ValueError('Timeline must cover the whole copy')
    return dict(status='unadopted source-timeline edit map',publication_approved=False,
                source_baseline=BASELINE,reference_filename=report['filename'],
                reference_movie_sha256=report['sha256'],render_manifest_sha256=MANIFEST_SHA,
                resolved_lesson_sha256=report['resolved_lesson_sha256'],
                media_read_here=False,encoded_frames_verified_here=False,
                fps=fps,total_frames=total,range_convention='start inclusive, end exclusive',
                scenes=scenes,cues=rows,source_markers=markers)


def document(data):
    def cell(text): return str(text).replace('|',r'\|').replace('\n',' ')
    lines=['# Source-only FFT pilot · frame-exact edit map','',
        '6 December 2026. **Source timeline only; unadopted and not approved for publication.**','',
        f"Reference: `{data['reference_filename']}` · {data['fps']} fps · {data['total_frames']} frames. SHA-256: `{data['reference_movie_sha256']}`.",
        f"Source baseline: `{data['source_baseline']}`. The matching [JSON map](source-edit-map.json) is derived from pinned resolved lesson/caption/render evidence.",'',
        'Every range is **start inclusive, end exclusive**. Frames are zero-based: '
        'the last included frame is 1919; 1920 is the endpoint, not an extra frame. '
        'At this constant 24 fps, divide a frame index by 24 for seconds. '
        'This is a production reference, not a certified EDL/NLE import format.','',
        'No movie was opened or decoded here. The hash is a reference from repository '
        'evidence, not a fresh check of a local movie. This map is not new encoded-boundary, '
        'playback, visual/clipping/equation-legibility or speech-sync evidence. '
        'The film remains silent; future speech needs its own actual alignment.','',
        '## Scene ranges','',
        '| Scene | Heading | Start frame | End frame (exclusive) |',
        '|---|---|---:|---:|']
    for s in data['scenes']:
        lines.append(f"| {s['id']} | {cell(s['heading'])} | {s['start_frame']} | {s['end_frame_exclusive']} |")
    lines += ['', '## Caption and active-panel ranges','',
        '| Cue | Scene | Frames [start, end) | Caption | Active panel |',
        '|---:|---|---|---|---|']
    for c in data['cues']:
        lines.append(f"| {c['cue']} | {c['scene_id']} | [{c['start_frame']}, {c['end_frame_exclusive']}) | {cell(c['caption'])} | {cell(c['active_panel'] or '—')} |")
    lines += ['', '## Source motion/equation landmarks','',
        'These markers describe the existing source logic, not measured subpixel motion completion. '
        'The ceiling equation begins with its second caption cue; the bar settles earlier.','',
        '| Scene | Event | Frame |', '|---|---|---:|']
    for m in data['source_markers']:
        lines.append(f"| {m['scene_id']} | {m['event']} | {m['frame']} |")
    lines += ['', 'The source-only ending occupies [1680, 1920); its disclosure starts at 1800. '
        'It offers notebook source, not a deployed lesson. The older '
        '[storyboard](storyboard.md) remains historical v7 context. Use the '
        '[exact-copy playback worksheet](SOURCE_PLAYBACK_REVIEW.md) for human review; '
        'the map cannot complete that review or grant movie access.','',
        '## Reproduction and limits','',
        'From `videos/`: `uv run --locked python source_edit_map.py --check`; '
        '`uv run --locked python -m unittest test_source_edit_map test_descriptive_transcript -v`. '
        'After a deliberate source change, use `--write` to regenerate only this map and its JSON. '
        'Rational frame-grid checks reject unrepresentable boundaries rather than round them. '
        'Existing pinned loader checks the manifest, resolved lesson, VTT and twelve render sources; '
        'no movie input or rendering dependency is used by the map generator.','',
        'Standard-library [Fraction documentation](https://docs.python.org/3.12/library/fractions.html) '
        'and [Python license](https://docs.python.org/3.12/license.html) checked 6 December 2026. '
        'No new renderer, dependency, font, asset or rights clearance. Human math/editorial/rights, '
        'intended-device/accessibility review, audio/route choice, parent reconciliation and '
        'explicit exact-version publication approval remain open.','']
    return '\n'.join(lines)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--check',action='store_true');group.add_argument('--write',action='store_true')
    args=parser.parse_args()
    _,lesson,report,_=load()
    data=build(lesson,report)
    outputs={JSON_PATH:json.dumps(data,indent=2,ensure_ascii=False)+'\n',DOC_PATH:document(data)}
    if args.write:
        for path,text in outputs.items(): path.write_text(text)
    elif any(path.read_text()!=text for path,text in outputs.items()):
        raise SystemExit('Generated source edit map is stale')
    print('Source edit map checked; no encoded-media, speech-sync or approval evidence generated.')


if __name__=='__main__': main()
