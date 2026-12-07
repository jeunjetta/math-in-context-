"""Original static illustration for the unpublished source-only companion."""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import PIL
from PIL import Image, ImageDraw

from descriptive_transcript import load, sha, ROOT
from lesson_model import metrics, context, compact, quotient
from render import BG, FG, MUTED, CYAN, AMBER, font

COPY = ROOT/'fft-latency/companion-figure.json'
BASELINE = '7e53d578bf89b27664418099236d5b8ed56a1cff'


def halving_metrics(lesson):
    """The fixed heading and alt text describe halving, not arbitrary gains."""
    m=metrics(lesson)
    if m['kernel_gain']!=2:
        raise ValueError('Halving illustration requires kernel_speedup=2; review copy/design before changing gain')
    return m


def geometry(lesson):
    m=halving_metrics(lesson)
    def width(key):
        value=1000*m[key]/m['baseline']
        if value.denominator!=1:
            raise ValueError('This figure requires exact integer-pixel time widths')
        return int(value)
    return [dict(y=y,first=width(first),other=width('other'),total=width(total))
            for y,first,total in ((240,'fourier','baseline'),(400,'new_fourier','new_total'))]


def resolve(lesson,copy):
    m=halving_metrics(lesson)
    values=context(lesson)
    values.update(saved_percent=compact(100*m['saved']/m['baseline']),
                  gain_equation=quotient(m['baseline'],m['new_total']))
    return {k:v.format_map(values) for k,v in copy.items()}


def render(lesson,copy):
    words=resolve(lesson,copy); bars=geometry(lesson)
    image=Image.new('RGB',(1280,720),BG); d=ImageDraw.Draw(image)
    boxes=[]
    def label(value,x,y,size,color=FG,bold=False,right=1200):
        face=font(size,bold)
        box=d.textbbox((x,y),value,font=face,anchor='lt')
        if not (0<=box[0]<box[2]<=right and 0<=box[1]<box[3]<=720):
            raise ValueError('Figure text overflows: '+value)
        boxes.append(dict(text=value,bounds=list(box),size=size))
        d.text((x,y),value,font=face,fill=color,anchor='lt')
    label(words['brand'],80,28,26,MUTED,True)
    label(words['title'],80,80,46,FG,True)
    for x,color,key in ((80,CYAN,'legend_fourier'),(520,AMBER,'legend_other')):
        d.rectangle((x,148,x+21,169),fill=color)
        label(words[key],x+36,145,28)
    m=metrics(lesson)
    for row,key,value in zip(bars,('before','after'),('fourier','new_fourier')):
        y=row['y']; cut=80+row['first']; end=80+row['total']
        label(words[key],80,y-48,32,FG,True)
        d.rectangle((80,y,cut-1,y+71),fill=CYAN)
        d.rectangle((cut,y,end-1,y+71),fill=AMBER)
        label(compact(m[value])+' ms',84,y+23,26,BG,True,right=cut-4)
        label(compact(m['other'])+' ms',cut+24,y+23,28,BG,True,right=end-12)
    label(words['saved'],80,510,36,CYAN,True)
    label(words['gain'],80,564,32)
    label(words['assumptions'],80,634,24,MUTED)
    label(words['qualifier'],80,672,24,MUTED)
    return image,bars,boxes


def png_bytes(image):
    stream=BytesIO(); image.save(stream,format='PNG',optimize=True)
    return stream.getvalue()


def export(out):
    _,lesson,report,_=load()
    copy=json.loads(COPY.read_text())
    image,bars,boxes=render(lesson,copy)
    # Rendering/fit validation precedes output creation. Never replace a package.
    out.mkdir(parents=True,exist_ok=False)
    outputs={'figure-1280.png':png_bytes(image),
             'figure-640.png':png_bytes(image.resize((640,360),Image.Resampling.LANCZOS)),
             'alt.txt':(resolve(lesson,copy)['alt']+'\n').encode('utf-8')}
    for name,data in outputs.items(): (out/name).write_bytes(data)
    fonts={Path(font(26,bold).path).name:sha(font(26,bold).path) for bold in (False,True)}
    evidence=dict(status='unadopted companion illustration',publication_approved=False,
        source_baseline=BASELINE,reference_movie_sha256=report['sha256'],
        resolved_lesson_sha256=report['resolved_lesson_sha256'],pillow=PIL.__version__,
        media_opened=False,geometry=bars,text_boxes=boxes,font_sha256=fonts,
        source_sha256={str(p.relative_to(ROOT)):sha(p) for p in
            (Path(__file__),COPY,ROOT/'lesson_model.py',ROOT/'render.py',ROOT/'descriptive_transcript.py')},
        output_sha256={name:hashlib.sha256(data).hexdigest() for name,data in outputs.items()})
    (out/'report.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n')
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    print(export(parser.parse_args().out))
