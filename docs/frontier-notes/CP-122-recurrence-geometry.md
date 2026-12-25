# CP-122 — The recurrence operator cannot independently choose its geometry
2026-12-25. Base 7320907422c55a45db7fa0d0727892a44d78d2fa. Status **EXACT_CONDITIONAL_NONIDENTIFIABILITY / NO_PHYSICAL_PREDICTION**. Parallel CP-06b/c adopted; no resimulation of its witness audit or Landau optimization. Protocol committed before execution at fc60eedc5cf3bc87a147fb50509594e1e89fa734. See [AAE report](../../applied/aae/README.md) for coordination, limitations, and executable receipt.

## Physical question
The user conjectures a single object produces arithmetic, geometric spectra and observer-dependent physics. Can recurrence, reversibility and finite information capacity alone force the additive Landau register resource or uniquely determine a geometric spectrum? No in the specified finite class. This is a structural obstruction and a design constraint on the next puzzle piece, not a refutation of every computational substrate hypothesis.

Prior art: [RAC](CP-LINK-01-landau-clock.md) uses Landau's established maximum-order optimization and explicitly chooses additive table cost. [CP-06b/c](CP-06b-witness-rac-compatibility.md) distinguishes full recurrence from static phase alphabet. [Zanardi, Lidar and Lloyd, Quantum tensor product structures are observable-induced (2004)](https://arxiv.org/abs/quant-ph/0308043) treats accessible operations and measurements as specifying subsystem decomposition; adopt this insight, do not claim discovery. Standard cyclic Cayley graphs and graph spectral moments give the following explicit control. Targeted abstract/documentation survey, no novelty clearance.

## Exact counterexample, no fitted parameters
Fix U on the 60-dimensional state space with U|r>=|r+1 mod 60>. It is a single 60-cycle. The CRT map r -> (r mod 3,r mod 4,r mod 5) is a bijection and conjugates U to simultaneous +1 on the three factors. The one-register implementation uses a cycle-table sum 60; the three-register realization uses 3+4+5=12. Both state counts and uniform Hartley/Shannon information are identical: log2(60) bits. For uniform distribution these are exactly the same entropy, not physical thermodynamic entropy. Thus dimension, recurrence spectrum and uniform state information do not select the additive table cost of the chosen implementation. Defining a minimal cost over factorizations is an additional architecture rule; physical accessibility/locality must independently determine feasible decompositions and resource accounting.

Now fix the same U, with the same recurrence spectrum, state space and no additional fitted scales. Define adjacency operators by choosing equally weighted powers U^s:
- cycle S={-1,1};
- six-neighbor circulant S={-3,-2,-1,1,2,3};
- CRT product S={-20,-15,-12,12,15,20}. Because 20 is a generator of Z3 only, 15 of Z4 only, and 12 of Z5 only, this is the product Cayley graph C3 x C4 x C5 under CRT (nonzero step 2 on C5 is isomorphic to ordinary cycle).

Each A_S=sum_{s in S} U^s is real symmetric and commutes with U. The associated graph Laplacian is |S|I-A_S. On the two six-neighbor graphs both vertex count and degree (6) agree, as does every temporal recurrence observable depending only on U. Yet tr(A_S^k)/60 equals the number of ordered length-k tuples of steps summing to zero modulo 60: since tr(U^j) is 60 iff 60 divides j, else zero. Explicit enumeration yields:

| Graph | Degree | closed walks k=2 | k=3 | k=4 |
|---|---:|---:|---:|---:|
| cycle | 2 | 2 | 0 | 6 |
| circulant | 6 | 6 | 18 | 122 |
| CRT product | 6 | 6 | 2 | 92 |

The two six-neighbor graphs cannot be cospectral: their third moments differ 18 vs 2, and identical degree means their Laplacian spectra differ as well. Even normalized adjacency third moments differ (18/216 vs 2/216). The difference is not merely a choice of units or number of neighbors. Exact finite walk enumeration and CRT uniqueness checked in validate_extended.py.

## What the next piece needs to be
Conditional conjecture (not established physics): an operational accessibility algebra and a local cost law jointly select the allowed powers, tensor decomposition, interaction generator and clock from a common object. Instead of declaring every geometry equally real, treat candidate projections as specified observable algebras; multiple projections can be mathematically consistent without implying physically existing other universes. A projection may hide the operators necessary to identify which extension realizes its observations.

A usable physical test would require independent justification of (i) accessible elementary transitions and which ones are local; (ii) the actual cost functional, update-time scale and coupling; (iii) a mapping from these graph moments to a calibrated observable, e.g. a spectral moment of an independently established Hamiltonian, including degeneracy/normalization and conventional rivals. Then a common predicted normalized third moment could distinguish the two toy graph choices without a per-observation fit. This is not a prediction for any material or clock. Neither candidate has a physically established observable; no empirical data accessed. A conventional 60-state digital realization yields precisely the same finite recurrence. No evidence of extra universes, hidden material, consciousness crossing sectors, or a simulation.

Decision: CP-09/10 remain gated; do not fit 12 or 60 to physical constants. CP-122 closes the finite recurrence-only identification question negatively. AAE is an engineering tool for testing exactly this type of observation equivalence. Future physics research must supply a named independently constrained physical model or a new source-derived principle, not simply more unconstrained geometric choices. Independent review pending.
