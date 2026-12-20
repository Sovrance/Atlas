# ATLAS-3B — Computational structure of Newtonian three-body dynamics
2026-12-19. User-directed research stream. Status ACTIVE / NO_NEW_PHYSICAL_PREDICTION. Base 8f9f21565c3387a91fdabb846e920acaea8af6e0.

## Objective
Discover and independently certify arithmetic or ordered-operator representations of restricted three-body dynamics that yield a new theorem, predictive compression, or a verified separation of easy and hard regimes. Keep the computational-substrate conjecture distinct from ordinary Newtonian dynamics. A successful conventional algorithm is not evidence of an underlying physical computer.

## Dependencies and scope
- Doron-Arad and Mossel, The Three-Body Problem is Computationally Hard, arXiv:2612.22767v1 (2026-12-14), https://arxiv.org/abs/2612.22767v1. Definition 1, Theorem 1, Technical Overview, Discussion and Eqs. (16a-e) inspected. Reported Lean verification not independently replayed. Rational inputs, planar collision-free promise, multiplicative distance approximation; hardness even with fixed observation time, but mass ratios vary with input. Polynomial-time general solver would imply P=PSPACE. Fixed complete initial configuration with only time input is explicitly open. Do not assert universal impossibility or PSPACE membership.
- Kawamura, Thies, Ziegler, MFCS 2018, DOI 10.4230/LIPIcs.MFCS.2018.30: restricted planar circular model average-case tractability in stated regime. Adopt, not generalize.
- Rein and Spiegel, IAS15, https://arxiv.org/abs/1409.4779; Rein and Tamayo, JANUS, https://arxiv.org/abs/1704.07715. Established high-order and reversible baselines; exact reversibility alone is not novelty. Adopt REBOUND after pin/license review. No software imported here.
- CP-LINK-01 arithmetic clock and CP-06b/c phase witness: reuse identifiability and recurrence constraints, not physical parameters. AAE pilot's observation/ambiguity tools are a possible dependency, not a proven advantage.
- Existing symbolic dynamics, periodic orbit catalogues, symplectic splitting, Koopman methods and ML prediction are mandatory prior-art audits before their respective work orders; no generic duplication.

## Work orders
| ID | Task | Gate |
|---|---|---|
| 3B-01 | Audit hardness and exact toy encounter grammar | Claim scope, proof dependency, exact checks; full Lean replay separate |
| 3B-02 | Locate compression boundaries in encounter grids and shift maps | Derive exact or certified approximation; account for bit complexity and intermediate singularities |
| 3B-03 | Fixed-mass / fixed-initial-state complexity | Audit scaling and fixed-parameter literature; no unsupported extension |
| 3B-04 | Ordered operator and observability representation | Compare symbolic dynamics and AAE; prove sufficiency or obstruction |
| 3B-05 | Identify tractable physical regimes | Independently specified domain and error bounds; no universal claim |
| 3B-06 | AI symbolic search and certificate generation | Held-out cases, matched budgets, no AI-as-oracle |
| 3B-07 | Compare with pinned numerical integrators | Matched errors, runtime including preprocessing, precision and failure rates |
| 3B-08 | Independent review and scientific verdict | Explicit scope, reproducible evidence, falsification; physical claims require independent observation |

## Coordination
Main HEAD, eight recent commits, relevant branches, open PRs (none), knowledge index/work orders/protocol inspected. Latest AAE validation commit 8f9f21565c3387a91fdabb846e920acaea8af6e0 and parallel PR #45 merge eafa3686f3fad9e176dbb94688996f2b14f02bdf inspected. No observed 3B overlap. CP-06d, CP-09/10 and AAE work not reassigned. Private or uncommitted work inaccessible. Branch research/3b-01-encounter-grammar claims 3B-01. No agents launched. No empirical target data used.

## First executed checkpoint
[3B-01 exact encounter compression and shift obstruction](3B-01-encounter-compression.md). Toy identities and rational checks completed; formal source replay outstanding. 3B-02 is the next gated research priority.

## 3B-02 checkpoint
[Shifted blocks](3B-02-shifted-blocks.md): exact digamma conjugacy, certified grouped reciprocal sum and finite linear-observable obstruction. Physical transfer gated on an independently specified encounter grid. No new physical prediction.

## 3B-02b / 3B-04a source gate
[Source and grammar gate](3B-02b-source-and-grammar-gate.md): published alternating-block error analysis adopted; long same-direction toy transfer closed for this construction. Conditional polynomial-time SLP compiler obstruction from published matrix-word bound; no general physical solver. 3B-03 and independently specified physical witness next.
