"""Decode six motion-landmark samples from the exact silent review; no approval."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, __version__ as pillow_version
import source_only_review as source
from verify_source_review import load_report, verify, verify_inputs

BASELINE='86b1abd069ee89cd43b0365cb67bfa649a4a7c9b'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def landmarks(data):
    scenes={s['id']:s for s in data['scenes']}
    result=[]
    for key,box in (('halve',(64,370,1220,565)),('ceiling',(64,240,1220,530))):
        scene=scenes[key]
        t=Fraction(str(scene['start']))+Fraction(str(scene['transition_seconds']))
        result.append(dict(name=key+'_settles',seconds=str(t),crop=list(box)))
    scene=scenes['ceiling']
    if len(scene['captions'])!=2:
        raise ValueError('Expected the two-cue ceiling scene')
    reveal=Fraction(str(scene['start']))+(Fraction(str(scene['end']))-Fraction(str(scene['start'])))/2
    result.append(dict(name='ceiling_quotient',seconds=str(reveal),crop=[64,240,1220,530]))
    for row in result:
        frame=Fraction(row['seconds'])*data['fps']
        if frame.denominator!=1 or not 1<=frame<data['duration']*data['fps']:
            raise ValueError('Landmark must be an interior exact frame boundary')
        row['frames']=[int(frame)-1,int(frame)]
    return result


def sample(movie, out):
    out=Path(out)
    if out.exists(): raise FileExistsError('Choose a new output directory')
    verified=verify(movie)  # pinned bytes/sources, all timestamps and full decode
    data=Path(movie).read_bytes()
    if digest(data)!=verified['sha256'] or len(data)!=verified['size_bytes']:
        raise ValueError('Movie changed after verification')
    rows=landmarks(source.lesson())
    numbers=sorted({n for row in rows for n in row['frames']})
    frames=out/'frames'
    frames.mkdir(parents=True)
    expression='+'.join(f'eq(n\\,{n})' for n in numbers)
    # Immutable verified input bytes; no private movie path in the saved command.
    command=['ffmpeg','-v','error','-n','-i','pipe:0','-vf','select='+expression,
             '-fps_mode','vfr',str(frames/'%02d.png')]
    subprocess.run(command,input=data,capture_output=True,check=True)
    files=sorted(frames.glob('*.png'))
    if len(files)!=len(numbers): raise ValueError('Unexpected sample count')
    images={}
    samples=[]
    for n,path in zip(numbers,files):
        with Image.open(path) as image:
            if image.size!=(1280,720) or image.mode!='RGB':
                raise ValueError('Expected native RGB 1280x720 sample')
            images[n]=image.copy()
        samples.append(dict(frame=n,seconds=str(Fraction(n,24)),
                            file=str(path.relative_to(out)),sha256=digest(path.read_bytes())))
    font=source.render.font(20)
    height=sum(2*(row['crop'][3]-row['crop'][1]+32) for row in rows)
    sheet=Image.new('RGB',(1156,height),'white')
    draw=ImageDraw.Draw(sheet)
    y=0
    for row in rows:
        box=row['crop']
        for n in row['frames']:
            draw.text((8,y+3),f"{row['name']} | frame {n} | {n}/24 s",font=font,fill='black')
            crop=images[n].crop(box)
            sheet.paste(crop,(0,y+32))
            y+=crop.height+32
    sheet_path=out/'motion-landmarks.png'
    sheet.save(sheet_path)
    # Do not write a successful receipt if source evidence or the input path drifted.
    verify_inputs(movie,source.render.ROOT/'fft-latency/source-only-review/fft-source-only-review.vtt',
                  load_report())
    result=dict(source_commit=BASELINE,movie_sha256=verified['sha256'],
        movie_bytes=len(data),render_source_commit=verified['render_source_commit'],
        render_report_sha256=verified['render_report_sha256'],
        sample_source_sha256=digest(Path(__file__).read_bytes()),
        source_files_checked=verified['source_files_checked'],
        media=verified['media'],full_decode_completed=verified['full_decode_completed'],
        tools=verified['tools'],pillow=pillow_version,
        font_sha256=digest(Path(font.path).read_bytes()),landmarks=rows,samples=samples,
        sheet=dict(file=sheet_path.name,width=sheet.width,height=sheet.height,
                   sha256=digest(sheet_path.read_bytes()),unscaled_crops=True),
        # Reproduction template only; no private local paths in public evidence.
        decoder_command=command[:-1]+['<new-output>/frames/%02d.png'],
        publication_approved=False,
        limitations='Six static decoded samples at three landmarks, unscaled crops. '
        'No automated text recognition, source-template similarity score, unseen-frame '
        'motion/pacing claim, full human/device playback, speech sync, accessibility or approval.')
    (out/'report.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('movie',type=Path)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    result=sample(args.movie,args.out)
    print('Six landmark samples decoded; publication_approved:',result['publication_approved'])
