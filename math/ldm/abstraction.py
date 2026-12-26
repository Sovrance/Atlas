"""Exact common state partitions for LDM-02b expected utility."""
from collections import defaultdict
from dataclasses import replace
from fractions import Fraction as F


def canonical(keys):
    ids = {}
    return tuple(ids.setdefault(k, len(ids)) for k in keys)


def signature(p, i, labels):
    result = {}
    for m in p.models:
        result[m.name, "terminal"] = m.terminal[i]
        for action, kernel in zip(p.actions, m.kernels):
            mass = defaultdict(F)
            reward = F(0)
            for j, obs, prob, r in kernel[i]:
                if prob:
                    mass[labels[j], obs] += prob
                    reward += prob * r
            result[m.name, action.name, "reward"] = reward
            result[m.name, action.name, "joint"] = frozenset(mass.items())
    return result


def witness(p, labels):
    """Return the first failed equality with source state indices, or None."""
    if len(labels) != len(p.states):
        raise ValueError("one block per state required")
    reps = {}
    for i, block in enumerate(labels):
        sig = signature(p, i, labels)
        j, reference = reps.setdefault(block, (i, sig))
        for key, value in sig.items():
            if value != reference[key]:
                return (j, i, key, reference[key], value)
    return None


def refine(p, depth=None, start=None):
    if depth is not None and (type(depth) is not int or depth < 0):
        raise ValueError("invalid depth")
    if start is not None and len(start) != len(p.states):
        raise ValueError("invalid initial partition")
    labels = canonical(start if start is not None else zip(*(m.terminal for m in p.models)))
    for _ in range(len(labels) if depth is None else depth):
        new = canonical((b, tuple(signature(p, i, labels).values()))
                        for i, b in enumerate(labels))
        if labels == new:
            break
        labels = new
    return labels


def quotient(p, labels):
    labels = canonical(labels)
    error = witness(p, labels)
    if error is not None:
        raise ValueError(error)
    blocks = tuple(range(len(set(labels))))
    reps = [labels.index(b) for b in blocks]
    models = []
    for m in p.models:
        prior = tuple(sum(w for i, w in enumerate(m.prior) if labels[i] == b)
                      for b in blocks)
        kernels = tuple(tuple(tuple((labels[j], o, prob, r)
                                    for j, o, prob, r in kernel[i]) for i in reps)
                        for kernel in m.kernels)
        models.append(replace(m, prior=prior, terminal=tuple(m.terminal[i] for i in reps),
                              kernels=kernels))
    return replace(p, states=blocks, models=tuple(models))
