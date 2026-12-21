import unittest
from search import ROOT, search, json

class TestAssets(unittest.TestCase):
    def test_catalog(self):
        ids = set()
        for name, folder, ext in [('data','png','png'),('icons','icons','svg')]:
            rows = json.loads((ROOT / (name+'.json')).read_text(encoding='utf8'))
            self.assertEqual({r['file'] for r in rows}, {str(p.relative_to(ROOT)) for p in (ROOT/folder).glob('*.'+ext)})
            for r in rows:
                self.assertNotIn(r['id'], ids)
                ids.add(r['id'])
                self.assertTrue((ROOT/r['file']).stat().st_size)
    def test_topics(self):
        for ticker,q,kind,expected in [
            ('HSG','day chuyen ton ma','image','ST03'),
            ('HSG','xuất khẩu','image','MA01'),
            ('HPG','HRC','image','ST01'),
            ('VSH','thuy van','icon','ic-rain'),
            ('REE','điện gió','icon','ic-wind'),
            ('','phụ tải','image','MA03'),
            ('BSR','phao SPM','image','OG01')]:
            self.assertEqual(search(q,ticker,kind)[kind][0]['id'],expected)
        self.assertFalse(search('NIM','MBB')['image'])
        self.assertFalse(search('điện gió','REE')['image'])

if __name__=='__main__':
    unittest.main()
