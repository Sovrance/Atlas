# CSO v0.6 — Fourier–Mellin completion and fixed spectral stress test
2026-12-12. CSA-08 partial analytic/numerical reproduction; CSA-05 fixed baseline failed. No physical bridge, matrix promotion, or Atlas RH/GRH proof.

## 1. Local-to-global grammar
For a primitive nonprincipal Dirichlet character chi modulo q with parity a (chi(-1)=(-1)^a), use the rank-one local factors. At an unramified prime p (p not dividing q), normalize multiplicative Haar measure by vol(Z_p^*)=1. On the valuation shells of Z_p minus zero, an unramified character with uniformizer value chi(p) gives the geometric series L_p(s)=sum_{k>=0} chi(p)^k p^(-ks)=1/(1-chi(p)p^(-s)). At a ramified prime of a primitive character, the local L-factor is 1; the unit integral of a nontrivial unit character is zero, not a normalized twisted state. The ramified local zeta integral requires a character-adapted test function; do not claim the spherical test integral is 1. At the real place the parity-matched Gaussian x^a exp(-pi*x^2), integrated with sign(x)^a |x|^s dx/|x|, yields pi^(-(s+a)/2) Gamma((s+a)/2). The completed function convention here is Lambda=(q/pi)^((s+a)/2) Gamma((s+a)/2)L(s,chi), absorbing the harmless extra q^(a/2). Conductor and root number enter through Fourier duality. Principal and imprimitive cases require separate completion/pole or missing-Euler-factor handling.

In Re(s)>1, -L'/L(s,chi)=sum_p sum_{k>=1} log(p) chi(p)^k p^(-ks). Differentiating the completed function contributes log(q/pi)/2 and psi((s+a)/2)/2 from the conductor and gamma factor. Together with the functional equation, contour shifting gives the standard Weil explicit formula used in v0.4 (under its test-function hypotheses). Thus these contributions have a common local-factor explanation, rather than being adjustable coefficients. This is an analytic reconstruction of classical mathematics, not an independent adelic trace operator or a proof of its limiting domain.

## 2. Theta/Mellin construction
Define Theta_chi(t)=sum over n in Z of chi(n)n^a exp(-pi*n^2*t/q), with chi(0)=0 and zero term omitted. Gauss sums and Poisson summation give
Theta_chi(t)=epsilon_chi*t^(-1/2-a)*Theta_bar_chi(1/t),
epsilon_chi=tau(chi)/(i^a sqrt(q)).
The Mellin integral is Lambda(s,chi) = (1/2) integral_0^infinity Theta_chi(t) t^((s+a)/2) dt/t. Split at 1 and use the theta transformation on the lower interval. Let B_chi(s)=(1/2) integral_1^infinity Theta_chi(t) t^((s+a)/2) dt/t. Then Lambda(s,chi)=B_chi(s)+epsilon_chi B_bar_chi(1-s). Each term is an exponentially convergent incomplete gamma series. This provides a common construction of the completed functions from character tables and Gaussian/Fourier data, with no zero inputs.

Implemented math/common_spectral/adelic_theta.py, mpmath 1.3.0, 40 decimal digits, finite theta sum N=120, B cutoff N=32 with N=24 comparison. Compare against the independent formula q^(-s) sum chi(j) HurwitzZeta(s,j/q), multiplied by the completion. This route is independent of the theta transformation algebraically but uses the same arbitrary-precision library. It is not interval-certified. The 11 fixed sectors are quadratic characters of conductors 3,5,7,11,13,17, the real primitive characters selected at 4 and 8, both quartic conjugate characters at 5, and the product at 12. No general primitive-character validator is claimed by this script.

Executed results: all 11 pass the unit root-number, theta and Mellin checks (55 theta comparisons at t=0.25,0.7,1,2,4; 33 Mellin comparisons at s=0.5+2i,0.8+5i,1.7+i). Max absolute theta discrepancy 1.434e-40; max relative Mellin discrepancy 3.537e-40. N24 vs N32 agrees at working precision, NOT a rigorous tail bound. Negating the root number fails the independent value comparison for all 11 sectors; maximum-over-three absolute discrepancies range 0.5267–3.0834. The two quartic root numbers numerically are 0.8506508083520399 +/- 0.5257311121191336 i. These are tests of known identities, not discovery of a new physical law.

## 3. CSA-05 — fixed v0.5 baseline (no retuning)
Existing dirichlet_ritz.py was verified at blob 373875dbebdf26c10cebc16262f3b0f6576297e4. Test the quadratic characters at 11,13,17 using K=8, center=12, width=3, step=.55, Hermite cutoff 10000, adaptive cutoff 20000. Score ordered first three positive Ritz values against published references after construction; the descriptive threshold is max absolute error <= .005. Report all failures. Reference values were visible in the research session; this is a fixed-protocol stress test, not a blinded or independent confirmation. The v0.5 parameter proposal preceded this run. No per-character settings changed.

| q | first three reference ordinates (rounded) | Hermite first three | max error H / adaptive | count below third reference+.005 (H/A) |
|---|---|---|---|---|
|11|2.477244,6.800708,8.971284|3.136615,7.141653,9.329498|0.659371 / 0.659334|2/2|
|13|3.119341,7.231591,8.625427|4.438033,9.030363,9.539175|1.798772 / 1.798770|1/1|
|17|3.728142,5.635591,7.282833|5.557551,9.796666,10.651909|4.161075 / 4.161084|1/1|

All three fail both numerical routes. Gram matrices nevertheless pass the existing positive numerical threshold. Hermite condition numbers 616.45, 388.40, 62.05 respectively; max all-eight route discrepancies 3.730e-5, 0.03557, 0.0004001. Thus merely raising numerical precision is not an adequate explanation for missing low modes. The window and finite basis can be insensitive to low-lying zeros. Prime-free controls give max first-three errors 7.082, 6.428, 5.804; wrong-parity controls 0.8204, 1.7988, 4.1610. Some wrong parity scores slightly improve, again demonstrating the weak discrimination of low Ritz accuracy. All report full Ritz arrays in script stdout. Prime-free is an ablation, not a matched stochastic null. The count below third reference+.005 is a descriptive diagnostic, not a completeness certification.

Source references: 11.10 from https://numberdb.org/Zeros_of_Dirichlet_L_functions (LMFDB-derived); 13.12 from https://www.lmfdb.org/L/1/13/13.12/r0/0/0; 17.16 from https://www.lmfdb.org/L/1/17/17.16/r0/0/0. Reference list precision in NumberDB is not independently certified there. LMFDB describes its degree-one zero data and rigorous computation at https://www.lmfdb.org/L/Completeness and its reliability pages.

Reproduction:
python3 math/common_spectral/adelic_theta.py
python3 math/common_spectral/heldout_ritz.py
Dependencies: mpmath 1.3.0, numpy 2.3.5, scipy 1.17.0. Both exact source blobs (b1f3f0504dc26ad6e5d567fcfd1691c0e205eb1d, 6450cb821f83b8683116c5f3e360702121680c1b) were executed locally and replays matched stdout byte-for-byte in that environment. The prior v0.4 solver is unchanged.

## 4. Stronger structural constraint and next work
The functional equation alone cannot select the spectrum. For a real character multiply the completed function by P(s)=1+(s-1/2)^2/T^2 for arbitrary T>0. P(1-s)=P(s), so the same reflection and root number persist, but extra zeros at 1/2 +/- iT are introduced. This example changes the Euler product/analytic data, and is only a counterexample to uniqueness from symmetry alone, not to the full L-function axioms. A shared generative law must constrain local factors, test functions, global gluing and the spectral representation together.

CSA-09 (proposed): derive an independent spectral observable from the common adelic scaling representation and a precisely specified quotient/trace, rather than taking the zeros as the multiplication spectrum by definition. Compare Connes's trace formula and Tate local distributions; track signs, pole terms, spectral type, ramification, domains and trace regularization. First construct local test-function identities, including ramified factors, and a finite rational lattice realization of Fourier/Poisson duality. A finite approximation must have an independently justified convergence and error story. No claim that the full operator follows from completed-function evaluation.

CSA-05b (proposed, freeze before running): the failed 11,13,17 cases are development data, not future holdouts. Compare localized multiscale windows covering the entire target interval and a basis-size rule tied to the predicted counting density log(q(1+|t|))/(2pi). Freeze a rank/conditioning threshold, residual gate, tail bound and multiplicity-aware counting criterion; do not select good windows based on reference zeros. Use unseen conductor families for confirmation and independent reference counts. Positive Gram alone is not a pass. No revised spectral reconstruction has been executed here.

CSA-06/07 physical bridge remains untested. The Fourier/Mellin analogy to quantum conjugate variables is not a physical equivalence. A common physical law must yield a dimensionless prediction independent of fitted atomic spectra and beat the conventional model. CSO-00b Lean replay and exact dependency graph are still open. Existing physical restraint classifications, Groundstate gates and previous certificates unchanged.

Sources:
- https://web.stanford.edu/~dkim04/blog/tate-thesis-1/ (local factors and Fourier transforms)
- https://web.stanford.edu/~dkim04/blog/tate-thesis-2/ (global zeta integrals and Poisson summation)
- https://openmaths.org/courses/NT-DIRL/NT-DIRL-05.html (theta transformation and functional equation)
- https://flintlib.org/doc/acb_dirichlet/l-functions.html (root-number and theta computational conventions)
- https://arxiv.org/abs/math/9811068 (Connes trace formula and absorption spectrum, proposed next audit)
