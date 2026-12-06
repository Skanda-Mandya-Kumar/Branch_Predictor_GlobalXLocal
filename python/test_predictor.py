import unittest
from predictor import Predictor,train
class Tests(unittest.TestCase):
    def test_counter(self):
        self.assertEqual([train(i,True) for i in range(4)],[1,2,3,3])
        self.assertEqual([train(i,False) for i in range(4)],[0,0,1,2])
    def test_history(self):
        p=Predictor("local",3)
        p.update(p.predict(0x100),True)
        self.assertEqual(p.lht[0],1)
        self.assertEqual(p.ghr,1)
        self.assertEqual(p.lht[1],0)
    def test_loop(self):
        for mode in ("local","global","gshare","tournament"):
            p=Predictor(mode,4); correct=0
            for i in range(1000):
                t=i%4!=3; x=p.predict(0x100)
                if i>=100: correct+=x.taken==t
                p.update(x,t)
            self.assertEqual(correct,900,mode)
if __name__=="__main__": unittest.main()
