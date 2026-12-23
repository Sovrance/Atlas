import unittest
from intervention_benchmark import *

class Tests(unittest.TestCase):
    def test_alias(self):
        p=actuators()
        self.assertEqual(tv(*readout(p,("inspect","inspect"))),0)
        self.assertEqual(tv(*readout(p,("set_x",))),F(1,2))
        self.assertEqual(checked(p,2)["score"],F(31,40))
        self.assertEqual(checked(p,1)["score"],F(1,2))
        self.assertEqual(checked(p,2,allowed={"inspect"})["score"],F(1,2))
    def test_no_feedback(self):
        self.assertEqual(checked(actuators(feedback=None),2)["score"],F(7,10))
    def test_same_and_costly(self):
        self.assertEqual(checked(actuators(same=True),2)["score"],F(9,10))
        self.assertEqual(checked(actuators(price=F(3,5)),2)["score"],F(1,2))
    def test_nominal_tradeoff(self):
        p=actuators(); n=checked(p,1,"nominal")
        self.assertEqual(n["score"],F(3,5))
        self.assertEqual(min(n["values"]),F(7,20))
    def test_tiger(self):
        p=tiger()
        for h in range(1,5):
            a=solve(p,h)
            self.assertEqual(a["score"],tiger_bellman(F(1,2),h))
            self.assertEqual(a["values"],evaluate(p,a["policy"],h))
    def test_invalid_observe(self):
        p=tiger()
        with self.assertRaises(ValueError):
            replace(p,actions=(p.actions[0],Action("open_left","observe",1),p.actions[2]))
    def test_invalid_policy(self):
        p=actuators()
        with self.assertRaises(ValueError):evaluate(p,("impossible",),2)
        with self.assertRaises(ValueError):evaluate(tiger(),("stop",),1)
    def test_kernel_mass(self):
        p=actuators()
        for i in range(len(p.actions)):
            _,b=masses(p,tuple(m.prior for m in p.models),i)
            self.assertEqual(tuple(sum(sum(w[h]) for w in b.values()) for h in range(len(p.models))),(1,1))

if __name__=="__main__":unittest.main()
