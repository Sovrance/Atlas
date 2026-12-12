# CSO v0.7 — finite local trace geometry and multiscale spectral development
2026-12-12. CSA-09 partial: exact finite identities; CSA-05b development: mixed result, overall 1/3. No physical bridge, matrix promotion, global trace proof, or independent RH/GRH proof.

## 1. Local trace mechanism
Connes's adelic trace formula interprets the critical zeros as an absorption spectrum, not simply the positive eigenvalues of a finite Hamiltonian. In the local field, the formal distributional trace of pullback by a nonidentity scalar w has a Jacobian factor |1-w|_v^(-1); a rigorous global result requires cutoffs, measures, quotient and distributional regularization. We test the finite p-adic UNIT-scaling analogue, not the full formula.

Let R_k=Z/p^k Z and S_w e_x=e_(wx), w a unit. Then Tr S_w counts fixed residues: (w-1)x=0 mod p^k, so Tr S_w=gcd(w-1,p^k)=p^min(v_p(w-1),k) for w!=1. For k>v_p(w-1) this stabilizes at |1-w|_p^(-1). At w=1 the trace equals p^k and diverges with k. Chinese remainder factorization multiplies traces of finite permutations; it is NOT the sum of local distributions in the global Weil explicit formula. Nonunit scaling on these finite rings is not invertible; no conclusion about its trace as a local-field dilation follows from this surrogate.

## 2. Ramification and Fourier normalization
For q=p^c, primitive local unit character chi and k>=c, define f(x)=bar chi(x mod q) on units of Z/p^k Z, zero elsewhere. With unnormalized additive Fourier transform (positive exponent), grouping residues into fibers gives
F_k f(y)=0 unless p^(k-c) divides y;
if y=p^(k-c)b, F_k f(y)=p^(k-c) tau(bar chi) chi(b).
Here chi(b)=0 on nonunits. The constant unit test is orthogonal to a nontrivial ramified character; its character-adapted conjugate test has normalized unit integral 1. At an unramified place the finite spherical indicator of p^j R_k transforms into p^(k-j) times the indicator of the annihilator subgroup p^(k-j) R_k. These are finite exact identities, not claims of an implemented p-adic zeta integral.

The character projection P_chi=(1/|R_k^*|) sum_(u unit) bar chi(u) S_u has rank k-c+1: each valuation orbit contributes one copy of the character when its quotient modulus is at least p^c, and none otherwise. Thus Tr(P_chi S_w)=chi(w)(k-c+1). Distinct character sectors occur inside the same independently specified finite scaling action, but the rank grows with k. This finite unit-sector calculation does not yet generate Dirichlet-zero spectra.

Executed stdlib-only local_trace.py; exact polynomial arithmetic modulo cyclotomic polynomials. Source git blob ae9e0b0db25d91b6e49108f89887f9d2697a83bb. 138 local fixed-point checks (104 in stabilized regime), 27 CRT checks, 774 spherical Fourier checks, 170 ramified Fourier checks, 6 character orthogonality and 67 character-projector trace checks. Includes primitive characters mod 3,4,5,7,8,9 (complex order-three at 9). Controls: identity traces [3,9,27], nonunit multiplication by 2 mod 8 has image size 4. No zero targets. These finite checks reproduce established mathematics and supply regression fixtures, not new trace theorems.

## 3. CSA-05b fixed development test
The previously failed q=11,13,17 cases are development data, NOT holdouts. Protocol written before executing revised method (math/common_spectral/protocol.md; local SHA256 19e7b11156d52d8c08dfaee8a410bf07d55c82dd3d7e3996748c32b3f78e3e4c). This is an internal development freeze, not an external preregistration. Two disjoint cells cover (0,10], centers 2.5,7.5; widths S=2.5 and 3.5 both required; K=ceil(4+4*S*log(q*(1+center))/(2*pi)); frequency spacing .35. Adaptive quadrature (prime cutoff 20000) and composite 64-node Gauss-Legendre (cutoff 40000) are separate integration routes, sharing the same special functions and explicit formula. Numerical Gram and generalized residual gates; all-integer Gaussian envelope for the omitted prime terms, evaluated in floating point. No rigorous archimedean tail or roundoff enclosure. No target fitting, deduplication or selecting a best width after observing outcomes. The reference lists contain exactly three positive ordinates in the interval (NumberDB q=11, LMFDB q=13,17).

| q | S=2.5 adaptive max ordered error | S=3.5 result | overall |
|---:|---:|---|---|
|11|8.39834e-9|4 levels; excess at 4.09360069|FAIL|
|13|1.82654e-8|3 levels, max error 2.80002e-5|PASS (development only)|
|17|1.76601e-8|4 levels; excess at 0.03713478|FAIL|

Both quadrature routes agree on these counts. Largest selected-level route difference across all settings is about 9.35e-10. All 12 cells per route across widths/conductors retained their full numerical Gram rank and passed the numerical residual/tail gate; this does NOT validate the resulting spectrum. S=2.5 gives 3/3 development passes; S=3.5 gives 1/3. Combined criterion gives 1/3. The prime-free controls either fail Gram or return excess levels; no control passes. Original fixed basis v0.6 errors were 0.659,1.799,4.161; this new method improves one resolution dramatically but fails robustness. Source blob 51832fc7751557710dcc5a4709eca165a42b8cca, local output SHA256 ff9824afb2f45ac3f4c15c1dd2d6676f1182f4d969d0496fcee36b432e8737b8. Exact output can be regenerated; numerical stdout hashes depend on numerical environment. Local Python environment NumPy 2.3.5, SciPy 1.17.0. No claimed independent implementation of the full explicit formula, interval enclosure, or full spectral convergence.

## 4. Candidate-class restriction: compressed residuals do not establish spectral validity
A finite Hermitian compression of an operator with a discrete spectrum can have Ritz values in gaps, even with zero compressed residual. Example: D=diag(-1,1), restrict to span of (1,1)/sqrt(2). The compressed eigenvalue is exactly 0 although 0 is not in the spectrum of D. Numerical agreement of two quadrature routes cannot repair this structural problem. The observed stable extra modes are consistent with spectral pollution; no claim about an infinite-limit sequence is made.

Proposed next gate CSA-05c: use a third moment matrix J_ij=W_chi(t^2 w conjugate(f_i) f_j), built without zero inputs (second derivative of Gaussian Fourier transform). For a vector v with positive norm v*Gv, the uncompressed multiplication residual squared in the conditional positive zero-measure representation is
r^2 = v*(J-2 lambda M+lambda^2 G)v/(v*Gv).
For real lambda, the distance to the support is at most r, by integrating (t-lambda)^2. The proof only establishes existence of a spectral point within the residual radius; it does not count multiplicity, rule out a missing zero, or give an intrinsic spectral realization. Enclose moments and cancellation with rigorous bounds before using this as a certificate. Add a completeness gate using independent zero counts or rigorous test-function upper/lower count bounds; if count is uncertified, refuse full-spectrum claim. Freeze a separate protocol before evaluating unseen conductors; do not use q=11,13,17 as holdouts. Both extra-level witnesses must remain in regression. Do not tune a variance threshold retrospectively to erase them.

## 5. CSA-09 next gate: from local trace to global geometry
The tested local fixed-point factor and ramified Fourier transform provide independently specified local ingredients. Next: explicitly construct local test-function distribution with additive self-dual Haar normalization, multiplicative Haar normalization, scaling Jacobian and the regularization at w=1; include nonunit scalings on Q_p using domain/cutoff bookkeeping and a real-place counterpart; prove each local distribution limit, then investigate the global rational quotient and signed absorption trace. Track whether spectral observable is a trace difference rather than a positive trace. A tensor product of local permutation traces is not the global explicit formula. Do not infer the global identity from finite checks. CSO-00b Lean dependency extraction, independent spectral operator and physical bridge remain open. Groundstate gates and historical evidence unchanged.

Sources:
- https://arxiv.org/abs/math/9811068 (Connes, trace formula and absorption spectrum)
- https://web.stanford.edu/~dkim04/blog/tate-thesis-1/ (local Fourier and zeta integrals)
- https://openmaths.org/courses/NT-ADL/NT-ADL-07.html (ramified local factors and Gauss integrals)
- https://numberdb.org/Zeros_of_Dirichlet_L_functions (11.10)
- https://www.lmfdb.org/L/1/13/13.12/r0/0/0 and https://www.lmfdb.org/L/1/17/17.16/r0/0/0 (reference lists)
