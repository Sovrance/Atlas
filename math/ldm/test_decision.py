import unittest
from decision import *
class Tests(unittest.TestCase):
    def fixture(self):
        return DecisionState(tuple(product(range(2),repeat=2)),
           ((F(3,8),F(3,8),F(1,8),F(1,8)),(F(1,8),F(1,8),F(3,8),F(3,8))),
           ("a","b","defer"),((F(1),F(1),F(-1),F(-1)),(F(-1),F(-1),F(1),F(1)),(F(0),)*4),
           (Query("nuisance",(F(0),F(1),F(0),F(1)),F(0)),
            Query("signal",(F(1,10),F(1,10),F(9,10),F(9,10)),F(1,10))),F(1,10))
    def test_discrimination(self):
        s=self.fixture()
        self.assertEqual(decision_identification(s),("UNDERDETERMINED",["a","b"]))
        self.assertGreater(information(s,s.queries[0]),information(s,s.queries[1]))
        self.assertEqual(solve(s)[0],Policy("signal","a","b"))
        self.assertEqual(min(solve(s)[1]),F(7,10))
        self.assertEqual(min(solve(s,allowed={"nuisance"})[1]),0)
    def test_permutation(self):
        s=self.fixture()
        for order in __import__("itertools").permutations(range(4)):
            self.assertEqual(solve(s)[:2],solve(permute(s,order))[:2])
            for q in s.queries:
                self.assertEqual(features(s,q,True),features(permute(s,order),next(x for x in permute(s,order).queries if x.name==q.name),True))
    def test_posterior(self):
        s=self.fixture()
        self.assertEqual(posterior(s,s.queries[0],1)[0],(0,F(3,4),0,F(1,4)))
    def test_budget_and_invalid(self):
        s=self.fixture()
        from dataclasses import replace
        t=replace(s,budget=F(0))
        with self.assertRaises(ValueError): values(t,Policy("signal","a","b"))
        with self.assertRaises(ValueError): values(s,Policy(None,"forbidden","forbidden"))
        with self.assertRaises(ValueError): replace(s,beliefs=((F(1),)*4,))
    def test_impossible_observation(self):
        s=self.fixture()
        self.assertEqual(posterior(s,Query("zero",(F(0),)*4,F(0)),1),())
    def test_negative_control_same_preference(self):
        from dataclasses import replace
        s=replace(self.fixture(),utility=((F(1),)*4,(F(0),)*4,(F(0),)*4))
        self.assertEqual(decision_identification(s),("FORCED",["a"]))
        self.assertIsNone(solve(s)[0].query)
    def test_outside_model_failure(self):
        from dataclasses import replace
        s=self.fixture()
        p=solve(s)[0]
        q=s.queries[1]
        t=replace(s,queries=(s.queries[0],Query(q.name,tuple(1-v for v in q.likelihood),q.cost)))
        self.assertEqual(min(values(t,p)),F(-9,10))
    def test_ranker_empty_and_wrong_width(self):
        from dataclasses import replace
        s=self.fixture()
        self.assertEqual(learned(replace(s,queries=()),[],True)[:2],solve(s,allowed=set())[:2])
        with self.assertRaises(ValueError): learned(s,[],True)
        with self.assertRaises(ValueError): train([replace(s,queries=())],True)
    def test_invalid_observation(self):
        s=self.fixture()
        with self.assertRaises(ValueError): posterior(s,s.queries[0],2)
        with self.assertRaises(ValueError): posterior(s,Query("bad",(F(1),),F(0)),1)
if __name__=="__main__": unittest.main()
