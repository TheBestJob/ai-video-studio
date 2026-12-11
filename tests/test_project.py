import unittest
from app.project import srt_time,subtitles
class Tests(unittest.TestCase):
    def test_time(self): self.assertEqual(srt_time(61.125),"00:01:01,125")
    def test_subtitles(self): self.assertIn("00:00:05,000",subtitles({"scenes":[{"duration":5,"dialogue":"Ciao"}]}))
