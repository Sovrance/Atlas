import unittest
from dataclasses import replace
from fractions import Fraction as F

from abstraction import quotient, refine, witness
from abstraction_benchmark import chain, duplicate, exhaustive
from intervention import Action, Model, Problem, solve
from intervention_benchmark import actuators, tiger


def correlated():
    # Source 0 reports the destination bit, source 1 reports its complement.
    h = F(1, 2)
    probe = (((2, 0, h, 0), (3, 1, h, 0)), ((2, 1, h, 0), (3, 0, h, 0)),
             ((2, 0, 1, 0),), ((3, 0, 1, 0),))
    guesses = tuple(tuple(((i, 0, 1, int(i == g)),) for i in range(4)) for g in (2, 3))
    model = Model("joint", (h, h, 0, 0), (0,)*4, (probe,)+guesses)
    return Problem(tuple(range(4)), (0, 1), tuple(Action(a, "intervene", 1)
                   for a in ("probe", "guess0", "guess1")), (model,), 2)


class Tests(unittest.TestCase):
    def test_joint(self):
        p = correlated()
        labels = (0, 0, 1, 2)
        self.assertEqual(witness(p, labels)[2][-1], "joint")
        with self.assertRaises(ValueError):
            quotient(p, labels)
        self.assertEqual(solve(p, 2)["score"], F(1, 2))
        # A naive representative-only merge falsely predicts perfect guessing.
        m = p.models[0]
        naive = replace(p, models=(replace(m, prior=(1, 0, 0, 0)),))
        self.assertEqual(solve(naive, 2)["score"], 1)
        self.assertEqual(refine(p), exhaustive(p))

    def test_terminal(self):
        self.assertEqual(witness(chain(2), (0, 0))[2][-1], "terminal")

    def test_reward(self):
        p = tiger()
        m = p.models[0]
        p = replace(p, actions=p.actions[1:], models=(replace(m, kernels=m.kernels[1:]),))
        self.assertEqual(witness(p, (0, 0))[2][-1], "reward")

    def test_second_model_veto(self):
        p = actuators()
        labels = (0, 0, 1, 1)
        self.assertIsNone(witness(replace(p, models=p.models[:1]), labels))
        self.assertEqual(witness(p, labels)[2][0], "M1")

    def test_delayed(self):
        p = chain(8)
        self.assertIsNotNone(witness(p, refine(p, 3)))
        self.assertEqual(len(set(refine(p))), 8)

    def test_labels(self):
        with self.assertRaises(ValueError):
            quotient(tiger(), (0,))
        p = duplicate(tiger(), 2)
        self.assertEqual(len(quotient(p, refine(p)).states), 2)

    def test_cancelled_reward_noise(self):
        p = chain(2)
        k = (((0, 0, F(1,2), -1), (0, 0, F(1,2), 1)), ((1, 0, 1, 0),))
        m = replace(p.models[0], kernels=(k,), terminal=(0, 0))
        p = replace(p, models=(m,), actions=p.actions[1:])
        self.assertIsNone(witness(p, (0, 0)))
