# Common spectral object — checkpoint v0.8 (development)

## Scope

This checkpoint tests one independently specified quantum representation against the local arithmetic scaling geometry of v0.7 and adds a stronger numerical spectral diagnostic. It does not establish a common physical origin, a global adelic trace, a positive realization of the Dirichlet spectrum, or RH/GRH. No Atlas matrix cell or Groundstate gate is promoted.

## CSA-10 — normalized dilation trace across local fields and a physical model

Let a be a nonzero scalar in a local field K, with Haar measure dx and normalized unitary dilation U_a f(x)=|a|^(-1/2) f(x/a). At a != 1 its fixed-point distributional trace factor is

    A_K(a) = |a|^(1/2) / |1-a|.

This follows from the delta kernel and the Jacobian of x -> (1-a^(-1))x. It is not an ordinary trace of a trace-class unitary. At the identity a different regularization is required.

For K=Q_p, compress to normalized indicators of the p^n cells of Z_p. Write a=p^d u/v with u,v p-adic units. For d>=0, a cell contributes p^(-d/2) precisely when (p^d u-v)x=0 mod p^n. For d<0, use the adjoint U_a*=U_(1/a), so the finite diagonal sum is unchanged under inversion. For units, nonidentity finite squared traces stabilize at p^(2 v_p(1-a)); at the identity the squared trace is p^(2n). Nonunit squared traces equal p^(-|d|). The executable uses exact rational squared traces, not floating-point p-adic approximations.

For K=R and a=e^t>0, introduce a dimensionless harmonic oscillator H=(P^2+Q^2)/2, [Q,P]=i, and the squeeze generator D=(QP+PQ)/2. Then U_a=e^(-itD) implements the canonical map diag(e^t,e^(-t)) (up to inverse convention). This representation is defined without any prime or zero data. The Mehler heat kernel gives the trace-class regulated quantity

    T(beta,t) = Tr(exp(-beta H) U_a)
              = [2(cosh(t) cosh(beta)-1)]^(-1/2), beta>0.

As beta -> 0+ and t != 0, T tends to 1/(2|sinh(t/2)|)=A_R(e^t), also |det(I-S_t)|^(-1/2). At t=0 the thermal trace diverges as beta -> 0. The finite, normalized thermal observable is T(beta,t)/T(beta,0). This is a model prediction for a squeeze overlap; it is not a measured observable or an energy-spectrum identification.

Route B evaluates the diagonal oscillator overlaps directly via Hermite wavefunctions and sums Boltzmann weights. Gauss-Hermite integration is polynomial-exact in exact arithmetic; the omitted Fock tail is bounded analytically by exp(-beta(N+1/2))/(1-exp(-beta)). Roundoff is not interval-bounded.

### Executed checks

- 240 exact finite local squared-trace checks (p=2,3,5,7; valuations -2 through 2; four unit ratios; cell resolutions 1 through 3).
- 90 exact rational product checks: for positive rational a!=1, the product over all places of A_v(a)^2 is 1, by the ordinary rational product formula. Thus multiplying these factors alone supplies **no** nontrivial global spectral structure. A quotient, local characters, phase data and an independent distributional trace prescription remain necessary.
- 15 thermal trace comparisons (beta=.25,.5,1 and t=-1,-.5,0,.5,1). Maximum closed-form vs Fock difference 2.310e-14; maximum analytic omitted-tail bound 1.695e-17. The larger numerical discrepancy is not covered by the tail bound.
- Three nonidentity beta->0 regulator sequences. The computed real limits at t=.25,.5,1 are respectively 3.989602290814, 1.979317581651, .959517375667.
- Phase countermodel: e^(ict)U_t induces the same conjugation of observables for every real c but shifts the generator and changes its trace phase. Fixed-point geometry alone does not identify the quantum generator or its spectrum. This is a mathematical analogue of the MPR nonidentifiability warning.

Status: model-level reproduction of established dilation/Mehler/fixed-point mathematics; **MATHEMATICAL_ANALOGUE_ONLY**, no independent physical data, no claim of unification.

## CSA-05c — beyond compressed residual

In the positive real-zero measure representation assumed for this numerical diagnostic, construct a second-moment matrix J=integral t^2 phi phi* dmu via the same prime-power/archimedean explicit-formula route as G and M. For a Ritz vector x with positive Gram norm, compute

    r^2 = x*(J-2 lambda M+lambda^2 G)x / (x*Gx).

This equals the squared norm of the uncompressed multiplication-operator residual divided by the norm squared, under the representation assumptions. The spectral theorem gives dist(lambda,supp(mu)) <= r in the exact setting. Unlike a residual of the compressed eigensystem, it detects vectors whose spectral mass is spread outside the trial subspace. The two-point control at +/-1 has compressed Ritz value 0, compressed residual zero, and uncompressed residual 1.

Use the pre-existing .005 ordinate tolerance as a development localization threshold, not as a fitted physical parameter. No reference zeros are used by the gate. Retain both v0.7 widths and both integration routes.

| q | Width 2.5 (each route) | Width 3.5 (each route) | Extra level at width 3.5 / residual |
|---|---|---|---|
| 11 | 3/3 localized | 0/4 localized | 4.09360069 / 17.89544 |
| 13 | 3/3 localized | 0/3 localized | none |
| 17 | 3/3 localized | 0/4 localized | .03713478 / 17.44602 |

The largest narrow-window residual is about .001497 (q=17). The extra levels are refused, but so are all the other broad-window levels at this threshold. A large residual does not prove a zero absent; the gate only refuses localization. A small residual alone does not establish multiplicity, uniqueness, completeness or a certified enclosure. The broad-window combined criterion remains failed. Both routes share the same analytic formula and are not independent spectral observations. J has no independent rigorous quadrature/prime-tail enclosure, and the positive real-zero measure interpretation is conditional. These are numerical development results only, not RH/GRH evidence.

## Replay

Run from repository root:

    python3 math/common_spectral/physical_trace.py
    python3 math/common_spectral/second_moment.py

Both require NumPy and SciPy; the second script imports the existing multiscale and Dirichlet Ritz modules. Source blobs verified against executed files: physical_trace.py 0231c1bfacdf42624d61b6a7aab8422a5c16b35d; second_moment.py c3a0985c33b3a886437a6ea1f4e721f829e58ac9.

## Next gates

1. Freeze the residual protocol before additional conductors; derive rigorous J error bounds, a positive-measure/assumption ledger and an independent reference count. Do not promote narrow-width development successes.
2. For CSA-09/10 build a regularized trace difference on explicitly defined quotient spaces, preserving unit/nonunit and character controls. Product-formula and phase countermodels are mandatory negative controls.
3. Develop a measurement-interface mapping for the normalized thermal squeeze overlap, with independently calibrated t and beta and a competing ordinary quantum model. Only actual independent data and discriminating predictions could warrant a physical bridge; agreement with standard quantum mechanics alone does not discriminate a common underlying object.

No historical proof, verifier, certificate or roadmap priority is changed.
