# 09 — Frontier gap ledger
[Knowledge base](README.md)

This parallel stream tracks independently sourced unsolved questions, precise scoped mathematical advances, and negative constraints. It is not a replacement for BRIDGE-02b, and cannot promote an arithmetic-to-physical prediction.

## FRONTIER-09 — Infinite-dimensional modular response
- Source: Tai Hsuan Yang, [arXiv:2609.09019v1](https://arxiv.org/abs/2609.09019v1), section 5.2. The infinite-local-dimension and finite-replica extensions motivate this work.
- Closest dependencies: Shirokov [2410.02686](https://arxiv.org/abs/2410.02686); Becker–Datta–Jabbour [2104.02019](https://arxiv.org/abs/2104.02019); Boes–Ng–Wilming [PRX Quantum 3, 010325](https://doi.org/10.1103/PRXQuantum.3.010325). Reuse established entropy continuity and variance estimates; stronger spectral-growth assumptions need precise comparison.
- Result: [analytic note](../frontier-notes/FRONTIER-09-modular-energy.md). Ordinary Gibbs condition plus a mean-energy bound does not imply uniform control of the second modular moment. The stronger square-root Gibbs condition gives a uniform tail bound and fixed-region form-continuity estimate; the spectral-count threshold is sharp for uniform tail control on the full energy ball. These are derivations pending independent review, not a novelty certificate.
- Status: GIBBS_SECOND_MOMENT_IMPLICATION_EXCLUDED; STRONGER_FIXED_REGION_FORM_CONTINUITY_DERIVED_PENDING_REVIEW. No claim that the diagonal counterexample has nonzero modular commutator. No thermal Hall identification or thermodynamic-limit control established.
- Next: independently review the derivations and compare exact prior-art statements, then investigate regional energy bounds and the growth of the constants with region size. A failure to make the bound uniform is a meaningful negative result.

## FRONTIER-09b/c/d — Growing regions and fixed local parent
- [Analytic checkpoint](../frontier-notes/FRONTIER-09-local-gap.md): archives the oscillator state-count obstruction; a fixed inhomogeneous two-leg qubit ladder with norm-one commuting rung projectors and unit gap has moving one-leg marginals whose reference-energy exponential moments approach one, entropy and vacuum trace distance vanish, but centered modular variance diverges. No nonzero J; growing cut, not translational invariance or Yang's disk/strip geometry. No conflict with area-law scaling.
- Adopt Yang Appendix F clipped singular-value transform to replace the previous inverse-cutoff continuity term by L sqrt(2 epsilon) plus energy-controlled second-log tails, for fixed regions. Infinite-dimensional HS extension and constants documented, pending independent review.
- Prior art: [Kuwahara 2026](https://arxiv.org/abs/2610.15199v1) excludes universal Renyi area laws below alpha=1 in d>=2; [Anshu–Harrow–Soleimanifar](https://doi.org/10.1038/s41567-022-01740-7) provides smooth spread bounds; [de Boer et al.](https://doi.org/10.1103/PhysRevD.99.066012) studies capacity of entanglement. Do not duplicate these results. No novelty clearance.
- FRONTIER-09e: seek geometry-dependent bounds that allow Markov defect decay to dominate size growth, rather than demanding absolute uniform moments. Stop generic example generation. No empirical prediction.

## FRONTIER-09e — Conditional bosonic cutoff transfer
- [Analytic checkpoint](../frontier-notes/FRONTIER-09e-bosonic-cutoff.md): for m oscillator modes and mean total occupation E, with delta=1/(2(m+1)), derive second-log tail <=32(1+E) delta^(-2) exp(-delta T/2). This avoids the enormous square-root Gibbs prefactor and permits polynomial region growth.
- Adopt Yang Theorem 2.1 and Appendix F: tensor-product occupation cutoff, common purification, weighted-vector comparison and entropy comparison transfer the finite-dimensional modular Markov-defect estimate to this class. Under polynomial mode/energy budgets and exponentially decaying CMI, obtain a polynomial times exp(-c ell/2) defect and conditional deformation error. Assumptions include geometry-uniform CMI and, for pure complementary flips, finite moments and polynomial budgets for participating regions. No claim that generic gapped ground states satisfy these premises.
- Prior art: Yang §5.2.2 already proposes cutoff removal; Winter (2016), Becker–Datta–Jabbour (2023), Shirokov (2016), and Tong et al. (2022) provide the adopted entropy, approximation and truncation foundations. Explicit modular error-budget combination is a scoped derivation pending review, not priority clearance. No code or target data.
- F09f: find a specific interacting bosonic state family with independently established occupation and local CMI bounds; F09g: unbounded charge-response extension only if suitable higher charge moments and symmetry-preserving cutoff are available. No physical-response identification or new prediction yet.

## FRONTIER-10 — Finite-replica stability
Open; no calculation or numerical certificate claimed. Audit [Gass and Levin's spurious modular commutator examples](https://arxiv.org/abs/2405.15892) and [Sheffer et al.](https://arxiv.org/abs/2512.04649), and Yang's quantitative approximate-Markov treatment before proposing a precise relative-error question. Do not reproduce known examples without a new falsifier. Fix error model, replica number, state class, normalization, and comparison theorem before testing. Reference only; no licenses or code imports authorized.

## Existing parallel results
[Topological response constraints v0.1](../frontier/topological-constraints-v0.1.md) (PR #36) concerns known topological-response ambiguity and exact tests. It does not constitute a target physical prediction.

## Handoff discipline
No experimental target accessed for FRONTIER-09; no numerical or proof-kernel replay performed; no external code imported. Use the agent protocol, pin source versions, and treat mathematical and empirical validation separately. Global verdict remains NONIDENTIFIABLE_NO_PREDICTION.

## FRONTIER-HALL-01/02 — Independent magnitude bound for discrete response lifts
[Checkpoint v0.7](../arithmetic-physical-bridge-v0.7.md) combines the existing residue-class constraints from FRONTIER v0.1 with published Onishi–Fu optical-weight bounds. Exact conditional singleton test; no new topological bound claimed. HALL-02 must independently certify the complete witness, optical bound (including spectral tails), and whether any discriminating consequence remains unknown. No sample selected, no target measurement accessed. Separate from ongoing FRONTIER-09e/10.

## FRONTIER-HALL-02/03 — Finite-correlation upper-bound certificate
FRONTIER-HALL-02: [independent witness audit and finite-correlation certificate](../frontier-notes/FRONTIER-HALL-02-correlation-certificate.md), commit 976d13918ddfff5cc63bec23c7f9d252131b54f4. No eligible prospective witness identified among reviewed experiments. Adopt Onishi–Fu's trace quantum-weight bound; derive certified finite spatial-correlation and finite-momentum upper bounds with explicit tails, plus an exact grid-invisibility counterexample. Public target results visible during literature audit; no numerical target used as an input. NO_PREDICTION.
HALL-03 seeks a specific bulk family with independently justified weighted covariance tail and finite-size transfer, with F09f/g coordination. No generic simulations or response fit. Existing HALL-01 criteria and scientific novelty gate remain binding.
