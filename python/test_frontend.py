import unittest
from frontend import Frontend
from btb import BTB
from ras import RAS
class Tests(unittest.TestCase):
    def test_recovery(self):
        f=Frontend(4,2);a,b=f.fetch([0x100,0x104])
        self.assertEqual(f.resolve(a[0],True,0x80),[b[0]])
        self.assertEqual(f.h.history,1)
        self.assertFalse(f.pending)
    def test_btb(self):
        b=BTB(1,2);b.update(0,8);b.update(4,12);b.lookup(0);b.update(8,16)
        self.assertIsNone(b.lookup(4));self.assertEqual(b.lookup(0),8)
    def test_ras(self):
        r=RAS(2);r.push(4);s=r.checkpoint();r.push(8);r.restore(s);self.assertEqual(r.pop(),4)
if __name__=="__main__":unittest.main()
