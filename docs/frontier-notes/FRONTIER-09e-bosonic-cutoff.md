# FRONTIER-09e — Bosonic energy cutoff and modular Markov stability
Date: 2026-12-12 (session date). Base main edd83ade0a623705e3e1dea340bca910a536e69b. Scope: finite regions of infinite-local-dimension oscillator lattices; analytic derivation conditional on adopted finite-dimensional theorem, pending independent review. No physical prediction, formal kernel replay, or numerical computation claimed. No empirical target accessed.

## 1. Source audit / adoption
Tai Hsuan Yang, arXiv:2609.09019v1, https://arxiv.org/html/2609.09019v1, explicitly proposes low-energy cutoff followed by cutoff removal in §5.2.2. Read Theorem 2.1, §2.3 (Theorem 2.9), Appendix F Lemmas F.1–F.2, and §5.2.2. Adopt finite-dimensional weighted modular Markov-defect bound, clipped singular-value Lipschitz bound, and elementary deformation identities. Do not independently reprove finite-dimensional results or claim the cutoff strategy itself is new. The contribution below is an explicit occupation-energy error budget that scales polynomially with the mode count, energy cap and log inverse error, for this restricted class.
- Winter, https://doi.org/10.1007/s00220-016-2609-8: energy-constrained entropy/conditional entropy continuity for oscillator systems. Adopt rather than optimize entropy constants.
- Becker, Datta, Jabbour, https://doi.org/10.1109/TIT.2023.3248228, https://arxiv.org/abs/2104.02019: energy-constrained infinite-dimensional entropy and Renyi continuity and finite-dimensional approximation. Closest source for trace-power estimates. Our elementary Holder estimate is used solely as an ingredient for weighted modular vectors, not claimed new.
- Becker, Datta, Jabbour, Shirokov, https://arxiv.org/abs/2410.02686: optimal von Neumann entropy continuity; do not reproduce.
- Shirokov, https://doi.org/10.4213/sm8561: infinite-dimensional conditional mutual information and recovery. Here all relevant entropies are finite; no new general definition or recovery theorem.
- Tong, Albert, McClean, Preskill, Su, https://doi.org/10.22331/q-2022-09-22-816: occupation cutoffs for real-time bosonic/gauge dynamics, with stronger bounds under extra assumptions. Not a modular-log continuity theorem; no duplication of dynamics simulation.
- Kim et al., https://doi.org/10.1103/PhysRevB.106.075147: bosonic lattice Laughlin modular commutator numerical study. No reproduction of known physical predictions or claim that its state family satisfies the assumptions below.
Searches: infinite-dimensional modular Markov defect / bosonic energy constraints, Renyi and surprisal moments, bosonic occupation truncation and modular commutator. Targeted review of exact Yang statements and abstracts/selected material of related work, not exhaustive priority clearance or independent proof of upstream theorems. Reference-only; no external implementation imported.

## 2. F09e-A: polynomial-in-region tail estimate
Let a finite region contain m>=1 bosonic modes with H=sum N_j dimensionless number operator. A state rho satisfies Tr rho H<=E. A physical energy bound can be used only with an independently justified comparison H_physical >= c H - C m (c>0) and compatible units. A many-body spectral gap alone is insufficient. The result allows correlated, non-Gaussian, non-number-diagonal states. Marginals on subsets inherit the same E upper bound.

Fix delta=1/(2(m+1)). Write p_i for eigenvalues of rho in decreasing order, and e_i for energy eigenvalues ascending with multiplicity. The passive rearrangement bound sum_i p_i e_i<=E follows from Ky Fan and integration over energy, as in FRONTIER-09. Holder with exponents 1/(1-delta) and 1/delta yields
  sum_i p_i^(1-delta) <= (1+E)^(1-delta) [Tr(1+H)^(-(1-delta)/delta)]^delta.
For occupations n_j>=0, 1+sum n_j >= (product_j(1+n_j))^(1/m). Since (1-delta)/delta=2m+1, the trace in brackets is bounded above by zeta(2)^m<=2^m, using the integral bound for zeta(2). Consequently sum p_i^(1-delta)<=2(1+E). For any nonempty subset use the same delta chosen from the full mode count: its trace is also <=2^m. No commutation assumption on rho and H.

Let K=-log rho on support, and T>=0. For x>=0, x^2 exp(-delta x/2)<=16/delta^2. Therefore
  Tr rho K^2 1_(K>T) <= [32(1+E)/delta^2] exp(-delta T/2).
At T=0 this bounds the full second modular moment. In particular the prefactor is O((1+E)(m+1)^2) and the tail decay rate is of order 1/m. This estimate is not an absolute size-uniform bound; that would contradict the previous negative controls. It is a direct replacement for the very large square-root partition-function prefactor in F09-B for this number-operator class.

## 3. F09e-B: explicit finite-cutoff transfer for modular Markov defect
Let X=ABC with nonempty regions, m total modes, rho_X any density operator with occupation cap E. Define u=I(A:C|B)_rho, well defined by four finite entropies (F09e-A). For a parameter 0<r<=1/2 let
  N=max(3,ceil(E/r^4)), P=product of local 1_[0,N](N_j),
  q=1-Tr rho_X P <= E/(N+1) <= r^4,
  sigma=P rho_X P/(1-q).
The inequality follows from 1-P<=H/(N+1). P commutes with H; Tr sigma H<=E/(1-q)<=2E. P is a tensor-product projector, not a total-energy subspace that destroys the tripartite factorization. It is a mathematical approximation, not a proposed physical postselection protocol.
Take a purification psi of rho_X and phi=P psi/sqrt(1-q) (P tensored with identity on auxiliary space). Then ||psi-phi||^2=2(1-sqrt(1-q))<=2q. Define common constants for all nonempty subsets R of X:
  B=32(1+2E)/delta^2,
  L=(2/delta) log(B/r^4),
  D=(2+sqrt(2)L) r^2,
  F=D+sqrt(2B) r^2.
For rho_R and sigma_R the squared log tails at L are <=r^4 and second moments <=B. L>=2. Adopt Yang Appendix F clipped log singular-value Lipschitz estimate (extension to compact HS amplitudes via block dilation already documented in F09a). Reshaping psi,phi into amplitudes for each R gives ||K_R(rho)psi-K_R(sigma)phi||<=D: two clipping errors each <=r^2 plus L||psi-phi||. Here and below modular operators are extended by zero off support for the full weighted vectors; cutoff at p=0 can be set to L since it acts on a zero amplitude. All vectors live in a common purification space; no claim of bounded modular operators or trace-class products.
Entropy comparison via S(rho_R)=<psi,K_R(rho)psi> gives |S(rho_R)-S(sigma_R)|<=F. Hence u_sigma<=w:=u+4F.
Define Delta_rho=K_AB+K_BC-K_B-K_ABC as a sum of weighted modular vectors. The norm of its action on psi equals the right-GNS norm of the defect, interpreted as a sum of HS vectors, not an assertion about an unrestricted sum of unbounded selfadjoint operators. The difference between rho and sigma defect vectors is <=4D.
Now apply the published finite-dimensional Theorem 2.1 to sigma, whose local dimension is N+1. All nonempty region dimensions >=4. If w<=1/2, the resulting bound is
  ||Delta_rho psi|| <= 4D + 14 sqrt(w [1+2m log(N+1)+log(1/w)]).
For w=0 the square-root term is zero by continuity. Justification: log(d_AB d_BC)<=2m log(N+1); x(1+c+log(1/x)) is increasing for 0<x<=1/2. For w>1/2 this small-CMI expression is NOT licensed; use trivial <=4 sqrt(B) or the finite theorem's large-CMI branch instead. Always take min with 4 sqrt(B) if desired. At fixed m,E,u=0, r->0 proves the defect vector vanishes (already-known exact Markov implication; not a novelty claim). For positive u sufficiently small one may set r=u; other choices need no fitting. This is a conditional transfer of Yang's theorem, not independent validation of it.

## 4. F09e-C: geometry growth and approximate deformation stability
Let ell->infinity index buffer width. Suppose for each local tripartition needed by Yang's deformation the number of modes and reference mean energy obey m<=C_m(1+ell)^s, E<=C_E(1+ell)^t, for fixed nonnegative s,t, and its CMI obeys u<=C_u(1+ell)^v exp(-c ell) with c>0, v>=0. These are assumptions, not consequences of locality or gap. Set r=min(1/2,exp(-c ell)); then
  B=O((1+ell)^(2s+t)),
  L=O((1+ell)^(s+1)),
  log(N+1)=O(1+ell),
  D=O((1+ell)^(s+1) exp(-2c ell)),
  w<=C_u(1+ell)^v exp(-c ell)+O(poly(ell)exp(-2c ell)).
For large ell, w<=1/2. By monotonicity substitute the displayed upper envelope for w, so even unusually small u causes no log singularity. The defect is O(poly(ell) exp(-c ell/2)); no uniform-in-region modular moment assumption needed. In particular this is a sufficient rate criterion, not an optimal exponent or a lower bound on A1 violations.

For finite sets of modes use weighted commutator form J=i(<K_X psi,K_Y psi>-<K_Y psi,K_X psi>), with inner product conjugate-linear first; equivalent to i Tr rho[K_X,K_Y] where products exist. For each nested pair R subset S the imaginary overlap is zero: clip both logs, trace to S and use stationarity of the bounded function of rho_S; take the weighted-vector limit via F09e-A. For disjoint regions the clipped operators commute and the same limit works. For complementary regions of a pure global state the modular vectors agree by Schmidt decomposition when finite; global finite lattices and finite moments assumed. Thus the algebraic cancellations in Yang §2.3 endpoint and middle moves extend at the level of the form. Each move is bounded by a sum of products of weighted defect norms from §3 with regional modular-vector norms <=sqrt(B_R). For all participating regions assume polynomial mode counts and mean-energy bounds, including any complementary regions used for flips. Polynomially many moves then telescope to O(poly(ell) exp(-c ell/2)) for the difference between the two partition values, conditional on the stated geometries and exact identities. This does not prove convergence to a nonzero invariant or its identification with c_-; no uniform thermodynamic-limit state construction, no quasi-local phase-path argument, no modular-flow converse or Hall charge extension. In particular polynomial ordinary correlation decay or exponential two-point clustering is not a substitute for the CMI premise.

## 5. Gates / priorities
- Independent review: verify the weighted vectors, cutoff factorization, Holder/passive ordering, constants, Yang finite theorem assumptions, nested form and pure complementary flips. Compare exact trace-power bounds to Becker–Datta–Jabbour before any originality claim. No code needed for these analytic estimates; no verification receipt should call them formal proofs.
- F09f: seek a *specific* interacting bosonic model with an independently justified occupation bound and the needed geometry-uniform CMI estimate. Do not confuse a gap or exponential two-point clustering with CMI, and do not claim a generic bosonic ground-state theorem. Review known bosonic Laughlin/modular calculations and identify what evidence is missing rather than repeating them.
- F09g: charge-response extension requires bounds on weighted unbounded charge products (at least suitable fourth occupation moments for the simplest bound) and exact symmetry-preserving truncation; no extension claimed here. 
- FRONTIER-10: independently audit finite-replica measurement and relative-error issues before undertaking a new task. No target values, no data exposure. The physical-law discovery objective still requires a noncircular common witness, observation map and new discriminating observable.
- Handoff to main agent: an infinite-dimensional model can retain its observable-response constraint without absolute uniform variance if explicit cutoff error and geometric CMI rate are controlled. This is an enabling mathematical constraint, not a prime-to-physics derivation. Preserve main BRIDGE-02b work.

Verdicts: POLYNOMIAL_OCCUPATION_TAIL_BOUND_DERIVED; CONDITIONAL_BOSONIC_MARKOV_DEFECT_TRANSFER_DERIVED_PENDING_REVIEW; CONDITIONAL_DEFORMATION_RATE_DERIVED_PENDING_REVIEW; NONIDENTIFIABLE_NO_PREDICTION. No novel physics or comprehensive mathematical priority claim.
