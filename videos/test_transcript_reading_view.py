import copy
import hashlib
from fractions import Fraction
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from unittest.mock import patch

import transcript_reading_view as view
from test_source_srt import cues as parse_vtt


class Parsed(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.tags=[]; self.text=[]; self.cues=[]
        self.current_cue=None; self.in_panel=False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        self.tags.append((tag,attrs))
        if tag=='li' and 'data-start' in attrs:
            self.current_cue=dict(attrs=attrs,label=[],panel=[])
        elif tag=='p' and self.current_cue is not None:
            self.in_panel=True

    def handle_endtag(self, tag):
        if tag=='p': self.in_panel=False
        if tag=='li' and self.current_cue is not None:
            self.cues.append(self.current_cue)
            self.current_cue=None
            self.in_panel=False

    def handle_data(self, text):
        self.text.append(text)
        if self.current_cue is not None:
            key='panel' if self.in_panel else 'label'
            self.current_cue[key].append(text)


class ReadingViewTests(unittest.TestCase):
    def setUp(self):
        self.inputs=view.source.load()
        self.html=view.document(*self.inputs)
        self.parsed=Parsed(self.html)

    def test_generated_freshness(self):
        self.assertEqual(view.OUTPUT.read_text(encoding='utf-8'), self.html)

    def test_keyboard_worksheet_is_bound_to_exact_file_not_browser_pass(self):
        doc=(view.source.FOLDER/'READING_KEYBOARD_REVIEW.md').read_text(encoding='utf-8')
        data=view.OUTPUT.read_bytes()
        self.assertIn(f'SHA-256: `{hashlib.sha256(data).hexdigest()}`',doc)
        self.assertIn(f'{len(data):,} UTF-8 bytes',doc)
        self.assertIn('Cannot assess — browser URL policy',doc)
        self.assertIn('not checked / matched / mismatch',doc)
        self.assertIn('A recommendation is not publication',doc)
        self.assertNotIn('- [x]',doc)
        self.assertIn('READING_KEYBOARD_REVIEW.md',
                      (view.source.FOLDER.parent/'README.md').read_text(encoding='utf-8'))

    def assert_timeline_matches(self, html):
        # Narrow archive HTML profile, not a general DOM/HTML validator.
        expected=parse_vtt((view.source.FOLDER/'source-only-review/fft-source-only-review.vtt')
                           .read_text(encoding='utf-8'))
        panels={}
        for scene in self.inputs[1]['scenes']:
            for i,(start,_,_) in enumerate(view.source.cues(scene)):
                if 'cards' in scene:
                    card=scene['cards'][i]
                    panels[Fraction(str(start))*1000]='Active panel: '+card['title']+' — '+card['description']+'.'
        actual=[]
        for cue in Parsed(html).cues:
            start=Fraction(cue['attrs']['data-start'])*1000
            end=Fraction(cue['attrs']['data-end'])*1000
            self.assertEqual((start.denominator,end.denominator),(1,1))
            label=''.join(cue['label']).strip()
            match=re.fullmatch(r'(\d+(?:\.\d+)?)–(\d+(?:\.\d+)?) s: (.*)',label)
            self.assertIsNotNone(match)
            self.assertEqual((Fraction(match[1])*1000,Fraction(match[2])*1000),(start,end))
            actual.append((int(start),int(end),match[3]))
            self.assertEqual(''.join(cue['panel']).strip(),panels.get(start,''))
        self.assertEqual(actual,expected)  # ordered, every cue, not text membership

    def test_each_caption_label_window_and_panel_matches_pinned_vtt(self):
        self.assert_timeline_matches(self.html)

    def test_misassociated_text_or_timing_fixtures_are_rejected(self):
        before=view.OUTPUT.read_bytes()
        def swap(text,a,b):
            a,b=escape(a),escape(b)
            self.assertEqual(text.count(a),1)
            self.assertEqual(text.count(b),1)
            return text.replace(a,'__SWAP_FIXTURE__',1).replace(b,a,1).replace('__SWAP_FIXTURE__',b,1)
        first=self.inputs[1]['scenes'][0]['captions']
        cards=self.inputs[1]['scenes'][5]['cards']
        panel=lambda card:'Active panel: '+card['title']+' — '+card['description']+'.'
        blocks=re.findall(r'<li data-start="[^"]+" data-end="[^"]+">[\s\S]*?</li>',self.html)
        self.assertEqual(len(blocks),19)
        fixtures={
            'caption words swapped':swap(self.html,first[0],first[1]),
            'panels swapped':swap(self.html,panel(cards[0]),panel(cards[1])),
            'interior attribute shifted':self.html.replace('data-start="52" data-end="55"',
                                                        'data-start="52.5" data-end="55"',1),
            'visible time shifted':self.html.replace('52–55 s: Numerical','52–56 s: Numerical',1),
            'whole cue order swapped':self.html.replace(blocks[2],'__CUE_FIXTURE__',1)
                .replace(blocks[3],blocks[2],1).replace('__CUE_FIXTURE__',blocks[3],1),
        }
        for name,html in fixtures.items():
            with self.subTest(name=name):
                self.assertNotEqual(html,self.html)
                # The previous global caption-presence check still passes.
                text='\n'.join(Parsed(html).text)
                for scene in self.inputs[1]['scenes']:
                    for caption in scene['captions']: self.assertIn(caption,text)
                    for card in scene.get('cards',[]): self.assertIn(panel(card),text)
                with self.assertRaises(AssertionError): self.assert_timeline_matches(html)
        self.assertEqual(view.OUTPUT.read_bytes(),before)

    def test_all_scene_visual_caption_and_panel_words_retained(self):
        spec,lesson,report,_=self.inputs
        text='\n'.join(self.parsed.text)
        self.assertEqual(len([a for t,a in self.parsed.tags if t=='section' and a.get('id','').startswith('scene-')]),8)
        cues=[a for t,a in self.parsed.tags if t=='li' and 'data-start' in a]
        self.assertEqual(len(cues),19)
        self.assertEqual((cues[0]['data-start'],cues[-1]['data-end']),('0','80'))
        for visual,scene in zip(spec['scenes'],lesson['scenes']):
            self.assertIn(visual['visual_description'],text)
            for _,_,caption in view.source.cues(scene): self.assertIn(caption,text)
            for card in scene.get('cards',[]):
                self.assertIn(card['title']+' — '+card['description']+'.',text)
        for assumption in lesson['assumptions']: self.assertIn(assumption,text)
        self.assertIn(report['sha256'],text)

    def test_navigation_and_basic_reflow_structure(self):
        ids=[a['id'] for _,a in self.parsed.tags if 'id' in a]
        self.assertEqual(len(ids),len(set(ids)))
        for tag,attrs in self.parsed.tags:
            if tag=='a' and attrs['href'].startswith('#'):
                self.assertIn(attrs['href'][1:],ids)
        self.assertIn('width=device-width',self.html)
        self.assertIn('overflow-wrap:anywhere',self.html)
        self.assertIn('Skip to reading text',self.html)
        self.assertNotIn('user-scalable=no',self.html)
        self.assertNotIn('maximum-scale',self.html)
        self.assertNotRegex(self.html,r'(?:[;{]\s*)height\s*:')
        for bad in ('position:fixed', 'white-space:nowrap', 'overflow:hidden'):
            self.assertNotIn(bad,self.html)

    def test_skip_target_explicitly_focusable_without_extra_tab_stop(self):
        # Source contract only: actual fragment-focus and next-Tab behavior
        # still require browser/keyboard testing, not this HTML parser.
        links=[a for tag,a in self.parsed.tags if tag=='a']
        self.assertEqual(links[0]['href'],'#main')
        targets=[a for tag,a in self.parsed.tags if a.get('id')=='main']
        self.assertEqual(len(targets),1)
        self.assertEqual(targets[0].get('tabindex'),'-1')
        self.assertIn('main:focus{outline:3px solid #152334;outline-offset:.25rem}',self.html)
        # Negative tabindex does not insert the long reading area into the
        # ordinary sequential Tab order; no positive reordering anywhere.
        for _,attrs in self.parsed.tags:
            if 'tabindex' in attrs:
                self.assertLessEqual(int(attrs['tabindex']),0)

    def test_no_active_or_automatic_external_resources(self):
        for tag,attrs in self.parsed.tags:
            self.assertNotIn(tag,('script','img','video','audio','iframe','object','form','link'))
            self.assertFalse(any(k.startswith('on') for k in attrs))
            self.assertNotIn('src',attrs)
        self.assertIn("default-src 'none'",self.html)
        self.assertNotIn('url(',self.html)
        self.assertIn('not approved for publication',self.html)
        self.assertIn('accessibility remain unverified',self._cli_message())

    def _cli_message(self):
        import io
        from contextlib import redirect_stdout
        stream=io.StringIO()
        with patch('sys.argv',['view','--check']),redirect_stdout(stream): view.main()
        return stream.getvalue()

    def test_escaped_text_and_rejected_active_link(self):
        spec,lesson,report,ending=copy.deepcopy(self.inputs)
        payload='<script>alert("fixture")</script> & words'
        spec['scenes'][0]['visual_description']=payload
        html=view.document(spec,lesson,report,ending)
        self.assertIn(payload,'\n'.join(Parsed(html).text))
        self.assertNotIn('<script>',html)
        self.assertIn('&lt;script&gt;',html)
        with self.assertRaises(ValueError): view.link('fixture','javascript:alert(1)')
        with self.assertRaises(ValueError): view.link('fixture','https://user:pass@example.test')

    def test_check_mode_no_write_and_stale_rejection(self):
        with patch('sys.argv',['view','--check']),patch.object(Path,'write_text') as write:
            view.main(); write.assert_not_called()
        with patch('sys.argv',['view','--check']),patch.object(Path,'read_text',return_value='stale'), \
                patch.object(view.source,'load',return_value=self.inputs),patch.object(Path,'write_text') as write:
            with self.assertRaises(SystemExit): view.main()
            write.assert_not_called()


if __name__=='__main__': unittest.main()
