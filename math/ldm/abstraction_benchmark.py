"""Replay the LDM-03a protocol with rational arithmetic."""
import json
import random
from dataclasses import replace
from fractions import Fraction as F

from abstraction import quotient, refine, witness
from intervention import Action, Model, Problem, evaluate, solve
from intervention_benchmark import actuators, tiger


def chain(n):
    advance = tuple(((min(i+1, n-1), 0, 1, 0),) for i in range(n))
    sense = tuple(((i, 0, 1, 0),) for i in range(n))
    m = Model("chain", (1,)+(0,)*(n-1), (0,)*(n-1)+(1,), (advance, sense))
    return Problem(tuple(range(n)), (0,), (Action("advance", "intervene", 1),
                   Action("sense", "observe", 1)), (m,), n)


def duplicate(p, copies):
    states = [(i, c) for i in range(len(p.states)) for c in range(copies)]
    random.Random(303).shuffle(states)
    index = {s: j for j, s in enumerate(states)}
    models = []
    for m in p.models:
        kernels = []
        for a, k in zip(p.actions, m.kernels):
            rows = []
            for i, c in states:
                dest = c if a.kind == "observe" else (c+1) % copies
                rows.append(tuple((index[j, dest], o, prob, r) for j, o, prob, r in k[i]))
            kernels.append(tuple(rows))
        models.append(replace(m, kernels=tuple(kernels),
                              prior=tuple(F(m.prior[i])/copies for i, c in states),
                              terminal=tuple(m.terminal[i] for i, c in states)))
    return replace(p, models=tuple(models), states=tuple(states))


def partitions(n, prefix=(0,)):
    if len(prefix) == n:
        yield prefix
    else:
        for b in range(max(prefix)+2):
            yield from partitions(n, prefix+(b,))


def exhaustive(p):
    # Independent pairwise sums, without the signature or refinement code.
    def valid(labels):
        for i in range(len(labels)):
            for j in range(i):
                if labels[i] != labels[j]:
                    continue
                for m in p.models:
                    if m.terminal[i] != m.terminal[j]:
                        return False
                    for k in m.kernels:
                        def row(t):
                            return (sum(w*r for _, _, w, r in k[t]),
                                    [sum(w for z, y, w, _ in k[t] if labels[z] == b and y == o)
                                     for b in sorted(set(labels)) for o in p.observations])
                        if row(i) != row(j):
                            return False
        return True
    return min((x for x in partitions(len(p.states)) if valid(x)), key=lambda x: len(set(x)))


def check(p, h):
    labels = refine(p)
    reduced = quotient(p, labels)
    scores = {}
    for mode in ("robust", "nominal"):
        a, b = (solve(x, h, mode) for x in (p, reduced))
        if (a["score"] != b["score"] or evaluate(p, b["policy"], h) != b["values"]
                or evaluate(reduced, a["policy"], h) != a["values"]):
            raise AssertionError((mode, h, labels))
        scores[mode] = str(a["score"])
    return [len(p.states), len(reduced.states), h, scores]


def run():
    train = [duplicate(chain(n), c) for n in range(2, 6) for c in (2, 3)]
    depth = next(d for d in range(11) if all(refine(p, d) == refine(p) for p in train))
    rows = []
    for n in range(6, 11):
        for c in (2, 3):
            p = duplicate(chain(n), c)
            proposal = refine(p, depth)
            repaired = refine(p, start=proposal)
            if repaired != refine(p) or len(set(repaired)) != n:
                raise AssertionError("repair mismatch")
            rows.append([n, c, len(set(proposal)), witness(p, proposal) is not None,
                         check(p, n-1)])
    small = [chain(4), duplicate(chain(3), 2), tiger(), duplicate(tiger(), 3),
             actuators(), duplicate(actuators(), 2)]
    for p in small:
        if exhaustive(p) != refine(p):
            raise AssertionError("exhaustive disagreement")
    return dict(fitted_depth=depth, training_cases=len(train), exhaustive_cases=len(small),
                chains=rows, rejected=sum(r[3] for r in rows),
                tiger=[check(p, h) for p in (tiger(), duplicate(tiger(), 3)) for h in range(1,7)],
                actuator=[check(p, 2) for p in (actuators(), duplicate(actuators(), 3))])


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
