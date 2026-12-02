import copy
from html.parser import HTMLParser
from pathlib import Path
import unittest
from unittest.mock import patch

import transcript_reading_view as view


class Parsed(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.tags=[]; self.text=[]
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag,dict(attrs)))

    def handle_data(self, text):
        self.text.append(text)


class ReadingViewTests(unittest.TestCase):
    def setUp(self):
        self.inputs=view.source.load()
        self.html=view.document(*self.inputs)
        self.parsed=Parsed(self.html)

    def test_generated_freshness(self):
        self.assertEqual(view.OUTPUT.read_text(encoding='utf-8'), self.html)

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
