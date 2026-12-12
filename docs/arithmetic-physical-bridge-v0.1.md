# Arithmetic-to-physical bridge — research specification v0.1
Date: 2026-12-12. Active mission after reset. Scientific verdict: NONIDENTIFIABLE_NO_PREDICTION for the initial candidate family. No physical matrix promotion. No claim of novel mathematics or physics.

## 1. Objective
Construct an arithmetic-side object R_A independently of the physical target; derive an observation map to a physical model R_P and then a dimensionless observable not supplied to the construction. Test against conventional theory and independent empirical data. A common label or a fitted spectrum is insufficient. Retain the adoption protocol and all existing evidence gates. Reference earlier work instead of rebuilding it.

## 2. First explicit candidate and exact obstruction
Use the established arithmetic operator H_A on l2(N+) with H_A e_n=log(n)e_n. The Bost–Connes shifts S_m e_n=e_(mn) satisfy H_A S_m=S_m(H_A+log m) on the natural domain. Define B_s=exp(-s H_A) for s>0. This bounded positive operator satisfies B_s S_m=m^(-s) S_m B_s. It gives normalized binding magnitude b_s(n)=n^(-s), with b_s(1)=1, b_s(mn)=b_s(m)b_s(n), and strict decrease. All s>0 obey these arithmetic rules. For s=2, H_P=-E_* B_2 reproduces the ideal spinless Coulomb bound-state *energy values*, but does not derive the exponent from arithmetic. Choosing it because hydrogen has an inverse-square spectrum is target-model input, not an independent physical prediction.

In fact every positive, strictly decreasing completely multiplicative function b on N with b(1)=1 is n^(-s) for some s>0. For n>=2 and integer k, let r=floor(k log_2 n). Then 2^r<=n^k<2^(r+1); monotonicity and multiplication imply b(2)^r>=b(n)^k>=b(2)^(r+1). Taking kth roots/logs and letting k grow gives log b(n)=log b(2) log_2 n. Thus even imposing all these assumptions fixes only a family, not s. No claim of a new theorem. This is the initial bridge nonidentifiability obstruction.

For a hypothetical positive reference frequency F, calibrate E_*/h=F/(1-2^(-s)) independently for each candidate. All candidates reproduce f_(1S->2S)=F. This common calibration observable has not been numerically read or fitted here. Conditional predictions for f_(2S->nS)/F=(2^(-s)-n^(-s))/(1-2^(-s)) differ. The existing PHYS-01 contrast D=(12544 f8-29160 f9+16625 f10)/(58329 F) gives:
|s|D exact|
|--:|--:|
|1|28/58329|
|2|0|
|3|0|
|4|203/39372075|
|5|58583/14646411900|
|6|1746509/765393138000|

These are ideal hypothetical model values, not measured hydrogen or full QED predictions. The difference between s=2 and s=4 establishes nonidentifiability of D from these premises, even after a single frequency calibration. The s=2 and s=3 zero results also exhibit an observation blind spot. Exact rational verifier [map_identifiability.mjs](../math/physical_bridge/map_identifiability.mjs) executes 6144 multiplication checks; the analytic proof holds for all integers and is not inferred from finite sampling. No target frequencies accessed.

## 3. Second obstruction: energy values are not physical states
In the bound spinless nonrelativistic Coulomb problem, eigenspace dimension at n is sum_(l=0)^(n-1)(2l+1)=n^2, associated with dynamical SO(4) symmetry. The standard arithmetic l2(N+) representation has multiplicity one for each n. A unitary equivalence between B_2 and normalized full bound Coulomb binding operator is therefore impossible; an S-state restriction could match values but would discard other states, and cannot establish a complete physical representation. The continuum scattering spectrum is outside this comparison. Fine structure, Lamb shifts, recoil and other effects are not included. A possible multiplicity-enriched arithmetic representation would require independent justification rather than appending n^2 copies merely to match known hydrogen. Need a map of operator algebras, states, symmetry and observables, not just spectral interpolation.

General caution: on discrete log n spectrum one can define a bounded function by assigning any bounded sequence at log n; its functional calculus reproduces that sequence. Mere existence of F(H_A) matching bounded levels is vacuous for discovery unless F is independently constrained. Do not optimize exponents, functions, state assignment or weights against target measurements.

Sources: Bost–Connes, Hecke algebras, type III factors and phase transitions with spontaneous symmetry breaking in number theory (1995), https://doi.org/10.1007/BF01589495; https://www.math.fsu.edu/~marcolli/BookVanderbilt.pdf (arithmetic Hamiltonian); NIST Atomic Spectroscopy https://physics.nist.gov/Pubs/AtSpec/node03.html; Gilmore, Hydrogenic atoms, https://doi.org/10.1017/CBO9780511791390.015 (SO(4) degeneracy). These established results are baseline facts, not Atlas discoveries.

## 4. Active work orders
- BRIDGE-01 (executed): typed initial candidates; prove underdetermination and reject direct full unitary spectral identification. PASS for exact fixture; scientific verdict NONIDENTIFIABLE_NO_PREDICTION.
- BRIDGE-02 (next): independently constrain the map, including its exponent/function, representation multiplicities and composition, without fitting target spectra. Audit oscillator/metaplectic and automorphic theta correspondence from existing work; Weil representation differs from Weil quadratic form. Investigate whether a fixed intertwiner or additional arithmetic invariant can force a *dimensionless* physical consequence; no assumption that one exists. Specify admissible morphisms and rival maps before testing. Do not derive the map by assuming Coulomb Hamiltonian and then claim Coulomb spectrum as discovery.
- BRIDGE-03: freeze candidate with shared witness ID, normalization/calibration provenance, predicted observable and rigorous uncertainty; use PHYS-01 development contrast and full conventional QED baseline, correlated data and rival models. Gate on BRIDGE-02. If not identifiable, return NO_PREDICTION.
- BRIDGE-04: precommit a previously unmeasured property and independent verification protocol; empirical comparison only after freeze. No existing public data called prospective holdout.
- ADOPT: use published software and operation inventories for named blockers only, with license/pin/replay rules in the adoption protocol. The external Weil archive remains inaccessible in prior execution; do not restart generic certification just to make progress.

Success is a new discriminating prediction verified by independent evidence, not a mathematical fit. Reject failed bridge candidates without weakening the gates. Historical research is archived by pinned README and remains reproducible.
