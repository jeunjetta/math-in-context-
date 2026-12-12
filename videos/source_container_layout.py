"""Read exact-review top-level MP4 box placement; not a decoder or MP4 validator."""
import argparse
import hashlib
import json
from pathlib import Path
import struct

BASELINE='d4a3360254baea9a2d9a7693af5a7e3e98ad00e3'


def boxes(data):
    """Walk common top-level size/type headers, never search payload strings."""
    result=[]
    offset=0
    while offset<len(data):
        if len(data)-offset<8: raise ValueError('Truncated base box header')
        size,kind=struct.unpack_from('>I4s',data,offset)
        to_eof=size==0
        header=8
        if size==1:
            if len(data)-offset<16: raise ValueError('Truncated extended size')
            size=struct.unpack_from('>Q',data,offset+8)[0]
            header=16
        elif to_eof:
            size=len(data)-offset
        if size<header or offset+size>len(data):
            raise ValueError('Box exceeds input or is smaller than its base header')
        result.append(dict(type=kind.decode('latin-1'),offset=offset,size=size,
                           base_header_bytes=header,size_to_eof=to_eof))
        offset+=size
    return result


def inspect(data):
    rows=boxes(data)
    moov=[r for r in rows if r['type']=='moov']
    mdat=[r for r in rows if r['type']=='mdat']
    if not rows or rows[0]['type']!='ftyp' or len(moov)!=1 or not mdat:
        raise ValueError('Outside the narrow expected ftyp/one-moov/mdat profile')
    return dict(boxes=rows,moov_before_first_mdat=moov[0]['offset']+moov[0]['size']<=mdat[0]['offset'],
                top_level_moof_present=any(r['type']=='moof' for r in rows),
                first_payload_byte=mdat[0]['offset']+mdat[0]['base_header_bytes'],
                top_level_bytes_accounted=sum(r['size'] for r in rows))


def audit(movie):
    # Reuse existing pins without invoking ffprobe or decoding a movie again.
    from verify_source_review import FOLDER, MANIFEST_SHA, load_report, verify_inputs
    report=load_report()
    captions=FOLDER/'fft-source-only-review.vtt'
    verify_inputs(movie,captions,report)
    data=Path(movie).read_bytes()
    digest=hashlib.sha256(data).hexdigest()
    if digest!=report['sha256'] or len(data)!=report['size_bytes']:
        raise ValueError('Input changed after identity check')
    layout=inspect(data)
    if not layout['moov_before_first_mdat'] or layout['top_level_moof_present']:
        raise ValueError('Unexpected review layout; investigate without automatic remuxing')
    verify_inputs(movie,captions,load_report())
    return dict(reference_source_commit=BASELINE,movie_sha256=digest,movie_bytes=len(data),
                layout_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                render_report_sha256=MANIFEST_SHA,source_files_checked=len(report['source_hashes']),
                **layout,full_decode_performed=False,publication_approved=False,
                limitations='Top-level box-size/placement inspection of pinned bytes only. '
                'No nested box/sample-table validation, codec decode, HTTP/range or progressive '
                'loading test, native/browser/tablet playback, accessibility, pacing, speech sync '
                'or publication approval. No media bytes changed.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('movie',type=Path)
    parser.add_argument('--out',type=Path,required=True,help='NEW receipt file; parent must exist')
    args=parser.parse_args()
    if args.out.exists(): raise FileExistsError('Existing receipt is not overwritten')
    result=audit(args.movie)
    with args.out.open('x',encoding='utf-8') as f:
        f.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__': main()
