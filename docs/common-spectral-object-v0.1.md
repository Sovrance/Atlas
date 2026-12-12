# Atlas common spectral object (CSO) — proposed addendum v0.1
Date: 2026-12-12. Status: PROPOSED; no physical matrix promotion.

## External theorem update
Alpöge announced RH and Dirichlet GRH on 2026-11-20. Sernau et al. released a compact rewrite on 2026-11-25. Rubinstein reports independent kernel and statement checks of both. Clay's 2026-12-04 statement acknowledges formal verification while awaiting rigorous human understanding. Scope: Dirichlet L-functions, not all automorphic L-functions. Atlas has not independently rebuilt these proofs. Preserve all historical finite Weil certificates and `rh_proof_claim: false` for Atlas artifacts. Register as external theorem, not Atlas discovery. Audit B13 CDL Miller's exact GRH scope and witness bound (including certified logarithm flooring or safe upper rounding) before issuing new theorem-dependent primality receipts; preserve existing receipts.

## Object hypothesis
Extend the existing R=(A, dagger, 1, omega, tensor, Phi, D, R_mu, C) with typed representations rho_ar and rho_phys and a nontrivial shared composition law. A direct sum of unrelated models is not evidence. Require independent generators, domains, observables, states, scaling and an inter-sector prediction. H_ar |n> = log(n)|n>; E_p=log(p); occupations add under integer multiplication. This is an established arithmetic quantum model, not a discovered physical Hamiltonian. Its thermal trace is zeta(beta) for beta>1. A twisted trace with chi(n) gives L(beta,chi); nontrivial zeros are not energy eigenvalues of H_ar. Introduce a separate candidate D_chi for zero ordinates, with multiplicities and a trace formula; no fitting diagonal entries to known zeros. No claim of recovering integer addition from the multiplicative monoid: require a compatible additive operation and distributivity independently.

## Candidates and gates
- CSO-A: Bost–Connes / arithmetic quantum statistical mechanics (baseline composition, time evolution, symmetry, thermal trace).
- CSO-B: Connes–Consani–Moscovici zeta spectral triples and adele scaling (candidate spectral geometry, not established universal object).
- CSO-C: Hilbert–Polya / Berry–Keating dynamical trace formula (arithmetic spectral target, not established physical realization).
- CSO-D: theta lift / arithmetic geometry from the 2026 proof (audit theorem dependency graph and three key inequalities before proposing physical maps).
- CSO-null: independent arithmetic and atomic operators, matched symmetry-class random matrices, and conventional atomic theory.

## Work orders
CSO-00: freeze external theorem scope, proof hashes, checker versions and independent receipts; review compact proof and identify mathematical structures, hypotheses and dependencies; keep external provenance distinct from Atlas-local verification.
CSO-01: finite exact arithmetic composition and twisted traces; recover formal coefficients up to N=256; negative controls. Included in math/common_spectral/validate.py; no unbounded inference from finite tests.
CSO-02: derive a candidate operator from primitives, establish self-adjoint domains, completeness/multiplicity, trace regularization; compare full explicit formula (prime powers, weights, archimedean and pole terms) and multiple Dirichlet characters. Hold out moduli and zero windows; compare against independent GUE/GOE/Poisson nulls, no per-window fitting. A finite fit is E3 only; a global identity requires formal proof.
CSO-03: recover addition/distributivity and the same nontrivial composition rule across sectors, not just spectral shape; require explicit intertwiner or shared algebra with fixed parameters and no independent-block construction.
CSO-04: preregister atomic tests using NIST level data with uncertainty, symmetry labels, and a fixed conventional QED baseline. Hydrogen/He+ fine-structure ratios and symmetry-resolved complex-atom or chaotic spectra; keep a species/transition held out. No normalization chosen after looking at holdout. Compare predictive likelihood and complexity against independent models. For physical claims require a dimensionless observable and out-of-sample prediction beyond standard theory.
CSO-05: assess free-parameter reduction only if a shared relation is independently justified; do not promote physical matrix cells without a certified bridge. Preserve existing Groundstate gates and do not begin its confirmation sampling.

## Matrix routing
Use a separate arithmetic row/overlay: Pos (Weil positivity theorem under appropriate hypotheses), Cmp (Euler products and multiplicative composition), Sym (functional equation and characters), Thm (arithmetic model partition function). Physical links remain conjectural: hbar Pos/Uni/Cmp, alpha and Class R derived spectra, flavor Top, gravity Pos only as methodological parallels. No physical H/P change. All four validations: statement fidelity, proof validity, model fidelity, empirical validity. No direct inference to fundamental constants from RH.

## Sources
- https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (proof verification and evolving human-readable guides; latest outline revision Dec 11)
- https://www.claymath.org/news/millennium-prize-problems-update/ (Dec 4)
- https://github.com/lsernau/grh-lean (compact proof)
- https://arxiv.org/abs/2511.22755 (zeta spectral triples)
- https://doi.org/10.1137/S0036144598347497 (Berry–Keating)
- https://ncatlab.org/nlab/show/Bost-Connes+system (arithmetic statistical system)
- https://www.nist.gov/pml/atomic-spectra-database (atomic data)

## Execution
Run `python math/common_spectral/validate.py` from the Atlas root after copying the three additive files. No third-party dependencies. The certificate is finite E0 arithmetic regression only; no physical bridge or common object discovery. No existing repository files modified by this overlay.
