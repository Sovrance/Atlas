# CSO checkpoint v0.3 — finite scaling-spectrum pilot
2026-12-12. Exploratory reproduction; no physical bridge or matrix promotion.

## CSO-02a: construction
Source: Connes, Consani, Moscovici, [Zeta Spectral Triples](https://arxiv.org/html/2511.22755v1), sections 2–5. Use x=lambda^2, L=log x, modes -N through N and D=diag(2*pi*j/L). Construct the Weil matrix Q from the pole contribution, archimedean contribution (including the analytic tail), and prime powers p^k<=x. No zero ordinates enter Q. If the lowest eigenvector xi is simple, even and has nonzero sum, subtract its eigenvalue from Q and form the quotient of the shifted form by its one-dimensional radical. The corrected operator A=D-(D xi) eta^T/(eta^T xi), eta=ones, descends to the quotient; with positive quotient metric G it is represented by G^(1/2) B G^(-1/2). The paper's conditional finite self-adjointness argument is not a proof of the infinite limiting construction.

Implementation: math/common_spectral/spectral_pilot.py (mpmath 1.3.0). Run python3 math/common_spectral/spectral_pilot.py. It prints numerical diagnostics, not a formal certificate. Compare only positive quotient levels strictly below the first untouched positive Fourier frequency 2*pi*(N+1)/L. Include the prime-free ablation as a gate negative, not a statistically matched null.

## Local exploratory run (core construction)
The core implementation was evaluated at 40 and 60 decimal digits; first three positive ordinates compared to mpmath zetazero targets. Results rounded to ordinary floating-point display:
| x | N | minimum gap | max first-three error | first untouched frequency |
|---:|---:|---:|---:|---:|
|3|8|1.8710e-5|0.0585775|51.4728|
|9|8|8.6969e-18|4.88533e-6|25.7364|
|13|12|1.4567e-26|below displayed double precision|31.8452|

All three produced the same displayed double-precision ordinates at 40 and 60 digits. The prime-free control returned an odd lowest eigenvector (evenness residual 2) in all three cases; do not normalize it or interpret its spectrum. Ordinary double precision becomes unreliable as the gap collapses; e.g. x=9,N=8 produced spurious low levels in the initial exploratory run. Do not infer that higher x alone improves error at fixed N. The uploaded pilot wraps the tested core with refusal checks; the final wrapper requires independent replay. No interval bounds, preregistered confirmation, independent quadrature implementation, full zero completeness or novel prediction are claimed. Target code shares mpmath with numerical construction; use a separate reference source in confirmation.

## CSO-02b: next gate
Freeze windows, cutoff path and numerical tolerance before confirmation. Independently implement quadrature or paper's special-function formulas, verify all matrix entries, residuals and tail handling; use interval or independently bounded error for lowest eigenvalue separation and metric symmetry. Add symmetry-preserving prime-power weight perturbations, matched random spectra and intentionally leaked diagonal targets. Do not conflate prime-free gate failure with model discrimination. Compare across fixed x with increasing N and across x along a declared path. Include zero counting and multiplicities. The asymptotic simple-even condition and convergence of the minimal eigenfunction to the relevant prolate construction are open in this spectral approach (paper section 8); RH from another proof does not discharge them.

## CSO-00b: exact dependency extraction remains blocked on Lean replay
Upstream [compact release](https://github.com/lsernau/grh-lean) documents Lean 4.35.0, Mathlib 56a00585 and substantial build resources. [Rubinstein's compact check](https://mrubinst.github.io/grh-lean-compact-check/) identifies src/Statements.lean and Main as statement/solution roots; its comparator export includes the five target declarations. Use pinned commit 72fead10 (full pin in v0.2). Obtain isolated checkout and cache, lake build, print axioms, sandboxed comparator against Challenge, then traverse Expr.const in theorem types and values from the five targets; emit edges with type/value provenance, declaration kind, imported module, hashes and SCC handling. A module-import graph is not a theorem dependency graph. Do not count imported declarations as proof-essential merely because reachable. No local graph was extracted here. External statement and machine verification status reaffirmed via [Waterloo](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) and [Clay](https://www.claymath.org/news/millennium-prize-problems-update/).

## CSO direction
Test the shared architecture of composition, scaling and information concentration before physical comparisons. Investigate prolate time-frequency concentration as an independent operator grammar. A resemblance to quantum uncertainty is a mathematical analogy, not evidence of a physical bridge. Preserve all Groundstate and physical-matrix gates. CSO-00b open; CSO-02a partial (exploratory reproduction); CSO-02b open (confirmation); CSO-03 through 05 open.
