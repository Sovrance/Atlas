import unittest
from sequential_benchmark import *
class SequentialTests(unittest.TestCase):
    def test_xor(self):
        s=parity()
        self.assertEqual(optimum(s,depth=1)[0],0)
        self.assertEqual(optimum(s)[0],F(9,10))
        self.assertEqual(myopic_then_lookahead(s),0)
    def test_costly(self):
        self.assertEqual(optimum(parity(F(3,5)))[0],0)
    def test_adaptive(self):
        s=adaptive()
        self.assertEqual(optimum(s)[0],F(9,10))
        self.assertLess(fixed_schedule(s)[0],optimum(s)[0])
    def test_model_semantics(self):
        s=model_switch()
        self.assertEqual(optimum(s)[0],F(2,5))
        self.assertEqual(rectangular_one_step(s,s.queries[0]),F(-1,10))
    def test_exact_replay(self):
        for s in (parity(),adaptive(),model_switch(),parity(reliability=F(4,5),ambiguous=True)):
            v,vec,p,_=optimum(s)
            self.assertEqual(v,optimum(s,pruning=False)[0])
            self.assertEqual(vec,evaluate(s,p))
    def test_calibration(self):
        s=calibration()
        self.assertEqual(optimum(s,depth=1)[0],0)
        self.assertEqual(optimum(s)[0],F(9,10))
        self.assertEqual(evaluate(s,optimum(s)[2]),(F(9,10),F(9,10)))
    def test_repeated_query_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(parity(),("query","0",("query","0",("stop","0"),("stop","1")),("stop","0")))
if __name__=="__main__": unittest.main()
