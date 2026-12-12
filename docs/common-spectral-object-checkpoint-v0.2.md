# CSO-00 / CSO-02 research checkpoint v0.2
2026-12-12. Additive research note. No physical matrix edit, no new Atlas RH proof, no Groundstate gate change.

## CSO-00 — external theorem provenance (source audit, not local replay)
Record: EXTERNAL_REPORTED_MACHINE_CHECKED, pending Atlas-local replay and dependency extraction. Scope: RH and Dirichlet GRH, not arbitrary automorphic L-functions. CMI's 2026-12-04 statement recognizes the announcement and formal verification but distinguishes it from rigorous human understanding and prize evaluation. Do not equate formal checking with acceptance or a physical theorem.

Sources accessed 2026-12-12:
- https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ — independent checks and evolving exposition; RH-only outline v1.5.15, revised 2026-12-11.
- https://mrubinst.github.io/grh-lean-verification/ — original archive, external SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc; Lean 4.33.1, Mathlib 0df444a3; report dated 2026-11-21: 175187 compiled/replayed modules, 1484729 declarations checked by nanoda.
- https://mrubinst.github.io/grh-lean-compact-check/ — compact proof, source https://github.com/lsernau/grh-lean commit 72fead102f663d5c7a407964a13dc0cf9d977207, directory grh-compact; Lean 4.35.0, Mathlib 56a00585. Report dated 2026-11-26: 794 modules compiled/replayed, six kernel checks accepted. Rubinstein's comparator ran without sandbox due to cluster restrictions; his overview reports separate sandboxed checks by Andrew Sutherland.
- https://www.claymath.org/news/millennium-prize-problems-update/ — CMI statement dated 2026-12-04.

External receipt names (verify types and exclusions against the challenge file in a local run): riemannHypothesis, riemannZeta_eq_zero_re, LFunction_ne_zero_of_half_lt_re, LFunction_eq_zero_re, LFunction_eq_zero_re_of_isPrimitive. Reported axioms: propext, Classical.choice, Quot.sound. Pin identifiers above are reported upstream, not hashes recomputed by Atlas.

### Semantic reconstruction: coarse dependency map
From Rubinstein's RH-only outline, not an extracted Lean declaration graph:
1. RH reduction (steps 1–4): reduce to a one-sided inert-prime sum over imaginary quadratic fields, including zero-density input.
2. Mechanism (steps 5–10): combine three theorems A/B/C to obtain the required prime bound.
3. Theorem layer (steps 11–14): the guide outlines the proofs; the formal development supplies the proofs. Rank-two lattice lifts are worked examples, not evidence of physical realization.
4. Terminal implication: RH. The Dirichlet GRH generalization requires a separate map; do not infer it from the RH-only outline.
Candidate extraction priority: typed quadratic fields, inert/split prime predicates, lattice-lift composition, and the hypotheses and inequalities required by A/B/C. Avoid calling any object necessary merely because one proof uses it.

Remaining CSO-00 deliverable: isolated clean checkout of the pinned compact revision; verify full dependency pins, compare all five challenge statements, audit axioms, run sandboxed comparator, archive logs and hashes, extract kernel declaration dependencies from theorem values AND types (exclude unrelated modules, preserve imported axioms), cluster by mathematical role, and trace each proposed bridge to a named declaration. Do not claim proof minimality from reachability. B13-CDL GRH/Miller taint stays unchanged until theorem scope and numerical witness bounds are checked in the relevant pipeline.

## CSO-02 — first analytic exclusion: spectral counting obstruction
Let H_A on l2(N_positive) be multiplication by log(n), with maximal domain sum (log n)^2 |psi_n|^2 finite. It is self-adjoint, bounded below, and has compact resolvent. Its counting function with multiplicity is N_A(T)=floor(exp T) for T>=0. Let D be a proposed semibounded zero-ordinate operator with positive zeta-zero ordinates as eigenvalues counted with multiplicity. Riemann–von Mangoldt gives N_D(T) = T/(2 pi) log(T/(2 pi)) - T/(2 pi) + O(log T). This counts zeros in the critical strip; identifying them with critical-line ordinates uses RH. These growth rates disagree even if RH holds.

For a fixed a>0, b real and bounded self-adjoint K, define B=a H_A+b I+K on Dom(H_A). B is self-adjoint with compact resolvent. Write k=||K||. The min-max principle implies |lambda_j(B) - (a log j+b)| <= k, whence for sufficiently large T,
floor(exp((T-b-k)/a)) <= N_B(T) <= floor(exp((T-b+k)/a)).
Thus N_B(T) grows exponentially and cannot equal N_D(T) asymptotically. This excludes unitary equivalence of the full spectra even after positive affine rescaling and bounded perturbation, including bounded finite-rank perturbation of H_A. It does not exclude finite-window fits, nonlinear functions of H_A, compression/quotients with a different counting law, unbounded interactions, operators on a different representation, or rank-one perturbations of a *different* base operator.

Independent consistency check: Tr exp(-t H_A)=zeta(t) converges for t>1 and diverges for 0<t<=1. For B the analogous threshold is t>1/a, by the same eigenvalue bounds. A positive zero-ordinate operator with N_D(T)=O(T log T) has a finite heat trace for every t>0 (integrate against the counting measure). Thus a positive affine change plus bounded perturbation cannot identify these heat traces either.

Status: classical analytic argument using standard spectral facts; not Lean-formalized or a new proof of RH. No novelty claim. This is a candidate-class exclusion, not a rejection of CSO as a whole.

### Candidate route after the exclusion
Prioritize scaling spectral triples, not modifying the diagonal log-integer Hamiltonian. Connes–Consani–Moscovici, Zeta Spectral Triples (2025-11-27), https://arxiv.org/abs/2511.22755v1, construct self-adjoint rank-one perturbations of a different scaling spectral triple on [lambda^-1, lambda], using finite Euler products. Their reported numerical approximation does not establish the limiting operator or GRH. A proof of RH by another method does not establish that convergence.

CSO-02a candidate interface: primitives and cutoff; explicit Hilbert space and domain; self-adjointness proof; multiplicities; normalization; trace regularization; limiting topology; full formula (including gamma/conductor, pole and prime-power terms); resource and tail bounds. No zero ordinates as fitted diagonal entries or operator construction inputs.
CSO-02b preregistration draft: compare candidate spectra to independently sourced zero windows with multiplicities and exact target definitions, matched symmetry-class nulls and a deliberately fitted-diagonal leakage control. Freeze cutoff policy, normalization, windows and tolerance before confirmation. Check Weyl counting, heat-trace asymptotics, symmetry and numerical convergence separately. Hold out conductor/character families for a GRH extension; don't assume the zeta construction generalizes. Use the existing B12 shared-mathematics trap as a null for claims of physical origin.
CSO-02c promotion requires a mathematically justified limit and trace identity, not an RH-like finite approximation. CSO-03/04 still require common nontrivial composition, independent physical model and a dimensionless held-out prediction, with conventional QED and independent arithmetic/physical models as baselines.

## Deliverable state
CSO-00 source and coarse dependency review: PARTIAL. Local proof rebuild and exact graph: OPEN.
CSO-01 existing finite E0 arithmetic benchmark: unchanged.
CSO-02 analytic exclusion and candidate interface: PARTIAL. Spectral triple implementation, independent numerical tests and formal certificate: OPEN.
CSO-03 through CSO-05: OPEN; no atomic/constant result. The current physical matrix and all existing certificates remain unchanged.
