# MPR checkpoint v0.2 — exhaustive graph identifiability and concentration baseline
Date 2026-12-12. Scope E0 exploratory computations, no physical matrix edit. PR #29 merged at c1b4424c95b02d7c0beace17be3113783964f151. CSO and MPR coexist on main.

## MPR-02b exhaustive finite calculation
Run `node math/multi_projection/tomography.mjs`; [result](../math/multi_projection/tomography-result.json). Enumerate all labeled edge masks for n=1..6, check connectivity, quotient by the complete vertex-permutation orbit (minimum mask representative). Check independent count of connected masks against sum of orbit sizes, disjoint orbits, known labeled/unlabeled counts, and reversal relabeling invariance for every representative. Exact BigInt traces through matrix order specify characteristic polynomials via Newton identities; retain dimensions including zero eigenvalues. Non-backtracking matrix size is 2m, no floating spectral comparison.

| n | labeled connected | unlabeled | adjacency-unique | combined-unique |
|---|---:|---:|---:|---:|
|1|1|1|1|1|
|2|1|1|1|1|
|3|4|2|2|2|
|4|38|6|6|6|
|5|728|21|21|21|
|6|26704|112|110|112|
|total|27476|143|141|143|

The only adjacency collision within this universe is n=6 masks 671 and 758 (bit order lexicographic vertex pairs, zero-based). Their diameters are 2 and 4 and both have zero four-cliques. The combined non-backtracking spectrum resolves the pair; degree and rooted closed-walk observations add no further discrimination in this small class. Adjacency alone forces diameter for 141/143 and four-clique count for 143/143, within universe; combined forces both for all. No blind split was performed: these are exhaustive conditional identifiability counts, not out-of-sample predictions. The prior 16-node rook/Shrikhande counterexample rules out generalization to arbitrary graphs. No independent second implementation of the orbit search has been executed.

## MPR-03a independent concentration baseline
Run `node math/multi_projection/concentration.mjs`; [result](../math/multi_projection/concentration-result.json). On [-1,1], c=TW, K_c(x,y)=sin(c(x-y))/(pi(x-y)), diagonal c/pi. The continuum operator is a compression of the Fourier band projector, hence positive contraction. Trace = 2c/pi. Trace squared here means Tr(K^2), not (Tr K)^2:
Tr(K^2)=2 integral_0^2 (2-u) [sin(cu)/(pi u)]^2 du.
Use Gauss–Legendre and composite midpoint Nyström rules, weighted symmetric matrices, n=32,64, same cyclic Jacobi eigensolver. Independently compare matrix squared trace with one-dimensional Simpson quadrature (16384 panels). Gates: Gauss-64 eigenvalues within [0,1] up to 1e-10, trace and eigensolver moment agreement 1e-10, Simpson squared-trace agreement 1e-9, Gauss 32/64 first eight eigenvalues max difference <1e-8. All pass. Rules and thresholds chosen in exploratory code, not a frozen preregistration; no interval bounds.

| c | trace | rank >=0.5 | rank >=0.01 | max midpoint64 vs Gauss64 first-eight difference |
|---:|---:|---:|---:|---:|
|1|0.636620|1|2|1.2661e-5|
|2|1.273240|1|3|4.0825e-5|
|4|2.546479|3|4|1.30496e-4|
|8|5.092958|5|7|4.38312e-4|
|16|10.185916|10|13|2.87677e-4|

Gauss 32/64 first-eight differences <=1.12e-15 on this grid; this is convergence agreement, not a rigorous error bound. Midpoint differs more and was not assumed equally accurate. The trace/rank scaling is consistent with classical Slepian theory; no universal capacity, Weil/prolate equality, or physical prediction established. Two discretizations share the same eigensolver; independent high-precision eigensolver, interval/tail bounds, threshold margin audits and matched-spectrum controls remain open.

## Next gates
MPR-02c: independently reproduce n<=6; freeze a larger candidate universe (n=7 or curated regular/cospectral families), hold out motif and distance observations, compare feature cost and actual ambiguity reduction; distinguish deterministic transforms from genuinely additional observations. Treat prior pair as an explicit negative control. Integrate exact observation-map fibers into M1/PIR only after interface review.
MPR-03b: compare this continuum compression with the exact prolate/Weil objects in CSO; declare domain, normalization, intertwiner candidate, norm/residual, independent high-precision discretization and falsifier. Include random orthogonal projectors and matched eigenvalue distributions as controls. Without a nontrivial map, record mathematical analogy only.
MPR-04a: metric quantum graph trace/length interventions as in v0.1; not executed. MPR-07 physical parameter prediction remains gated on CSO-03/04.

Execution provenance: the exact functions committed in the two new .mjs files were evaluated in a JavaScript isolate prior to upload. Node wrappers, full Atlas regressions, and independent replay remain pending. These are E0 finite exploratory results; no change to CSO, Groundstate, restraint matrix or B13-CDL taint.
