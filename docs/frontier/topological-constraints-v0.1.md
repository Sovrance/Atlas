# ATLAS Frontier checkpoint v0.1 — topology, anomaly constraints and missing response data
Date: 2026-12-12. Complementary exploratory track under the controlling arithmetic-to-physical bridge specification. Scientific verdict NONIDENTIFIABLE_NO_NEW_PREDICTION. No change to BRIDGE-01–04, physical matrix, evidence gates or main agent's Coulomb research.

## FRONTIER-01: observables beyond energy
The goal is an independently forced dimensionless physical observable, not a catalog of coincidences. Prioritize global constraints that restrict possible phases without fitting the target spectrum.
- Fusion and braiding: discriminant group, bilinear and quadratic forms; probes include interferometry with calibration of dynamical and Aharonov–Bohm phases.
- Charge fractionalization and symmetry action: charge modulo one, flux-insertion anyon and translation fractionalization; probes include independent charge/flux measurements and symmetry diagnostics.
- Electrical response: dimensionless sigma=Hall conductance/(e^2/h), or the equivalent normalized conserved-particle response for neutral atoms.
- Thermal response: chiral central charge c_- in units pi^2 k_B^2 T/(3h), with independently established low-temperature bulk gap and edge/measurement equilibration. Two-terminal conductance is not automatically thermal Hall conductance.
- Higher central charges/partial rotations and edge gappability: adopt Kobayashi et al. (2024) and subsequent higher Hall work rather than recreate known results.
- Other directions (not executed): global symmetry anomalies, holonomy, spacetime and internal-symmetry representation constraints, entanglement and subsystem structure. No claim of missing spatial dimensions.

## FRONTIER-02/04: an exact response map with no target fitting
Adopt the established bosonic Abelian Chern–Simons description with nonsingular symmetric even integral K and integer charge vector t. Fix orientation and charge conventions. This is a low-energy effective description; whether a given natural system realizes it is a separate physical identification obligation.
  G=Z^n/KZ^n
  q(x)=x^T K^(-1)x/2 mod 1
  B(x,y)=x^T K^(-1)y mod 1
  Q(x)=B(t,x) mod 1
  sigma=t^T K^(-1)t
  c_-=signature(K).
For nondegenerate B every charge character corresponds to a unique class [t]. The charged Gauss sum is a translate of the ordinary Gauss sum:
  sum_x exp(2 pi i (q(x)+Q(x))) = exp(-2 pi i q(t)) sum_x exp(2 pi i q(x)).
Proof: q(x+t)=q(x)+q(t)+B(x,t) and translation permutes G. In combination with Gauss–Milgram, the normalized charged Gauss sum has phase exp(2 pi i (c_-/8-sigma/2)). This is classical quadratic-form arithmetic and established topological response theory, not a novelty claim. Charge fractionalization data plus quadratic form fixes sigma modulo 2, and quadratic form fixes c_- modulo 8. This is not a derivation of K,t from primes or an independently established common arithmetic–physical object.

### Exact finite regression
Run node math/frontier/topological_constraints.mjs. The core function executed in a JS isolate; the standalone wrapper is not separately replayed here. Recorded output in topological-constraints-result.json. Test all rank-two K=[[a,b],[b,d]], a,d in {-4,-2,0,2,4}, b in {-3,...,3}, 0<|det K|<=24. These are matrix presentations, not 158 inequivalent phases. Enumerate quotient representatives by BFS using adjugate residue keys. D=|det K| and modulus 2D give exact quadratic numerators; pairing and charge have denominator D. All Number operations in this bounded portion use small exact integers; E8 minors use BigInt. The test compares exponent histograms (stronger than equality of complex sums), not floating phases.
Executed: 158 matrices; 1,216 charge-sector/shift checks, 1,216 distinct-character checks, 13,600 polarization checks, 27,200 representative-shift checks. E8 leading principal minors 2,3,4,5,4,3,2,1 certify positive definiteness and determinant 1. No target measurement entered the construction.

## FRONTIER-05: two independent unobservable response shifts
Neutral E8 stacking adds signature 8, determinant 1, and zero electrical response, without altering the finite discriminant form or charge character. A charged hyperbolic block U=[[0,1],[1,0]], t_U=(1,1), has determinant -1, signature 0 and sigma=2. It gives the bosonic integer Hall stacking ambiguity without altering anyon sectors or charges modulo one. Orientation-reversed blocks supply negative increments. Thus all (sigma+2k,c_-+8l), integers k,l, are possible at the abstract stacked-theory level with identical charge-labeled finite quadratic form. This is a lower bound on nonidentifiability, not a claim that every stack is realizable by a fixed microscopic Hamiltonian or filling. Full system equivalence must not quotient away measurable invertible layers. This counterexample is distinct from the main agent's Coulomb multiplicity obstruction and imports known physics.

The toric-code and double-semion fixture uses K_TC=[[0,2],[2,0]], t_TC=(0,1), and K_DS=diag(2,-2), t_DS=(1,0). The common abstract fusion group is Z2^2; charge character x/2 is equal under the coordinate identification, but topological spins are {1,1,1,-1} versus {1,1,i,-i}; c_-=0 for both; reference sigma=0 versus 1/2. A spin observation distinguishes them, but does not fix integer stacking.

## FRONTIER-03: symmetry/filling constrains the hidden electrical shift
Adopt Lu–Ran–Oshikawa (Annals of Physics 413, 168060, 2020), Theorem 2 Eq. (26): for a gapped 2D charge-conserving system preserving magnetic translations, with no permutation of anyon types in the symmetry fractionalization setup, rho = phi*sigma + Q(a) mod 1. Here rho is filling per physical cell, phi is flux per physical cell in flux-quantum units, a is the independently specified background anyon, and Q(a) is its charge modulo one (mutual phase with fluxon). Fix flux representative and corresponding background convention; a change phi->phi+1 changes a by minus fluxon. Do not infer a from target Hall data. Do not assume continuum Galilean invariance, zero field, or gap alone implies the lattice theorem.

Let sigma=s0+2k from the bosonic response residue, phi=p/m reduced, and X=m(rho-Q(a))-p*s0. Then 2p*k=X mod m. A solution requires X integral and divisible by gcd(2p,m); if consistent, k is one residue class mod m/gcd(2,m). Equivalently sigma is fixed modulo lcm(2,m), conditional on the common witness. The exact verifier checks 153,000 finite parameter cases against direct congruence enumeration (D=1..8 rational denominator for s0, flux denominator m=1..12, all reduced 0<=p<m, s0=s/D in [0,2), rho=r/(Dm), background zero). Nonzero background controls are separate fixtures. This is an implementation delta for combining known constraints, not a new anomaly theorem.

Example at phi=1/3, rho=1/6, vacuum background:
- TC sigma=2k: no allowed k.
- DS sigma=1/2+2k: k=0 mod 3, so sigma=1/2+6j.
- TC with background charge 1/2: k=1 mod 3, so sigma=2+6j. Thus independently unknown background changes the exclusion.
At phi=1/4, rho=1/8, DS vacuum background: sigma=1/2+4j. A charge-1/2 background instead gives sigma=5/2+4j. Their union restores the entire mod-2 ambiguity. All values are hypothetical model constraints, not predictions for a measured sample. A consistent congruence is only necessary, not proof of phase existence. Neutral E8 ambiguity remains. No unconstrained stacking is asserted to preserve microscopic filling and translation fractionalization.

## FRONTIER-06/07: candidate empirical gap and decision
Published evidence is development material only. A 2023 bosonic optical-lattice Laughlin experiment (Nature, DOI 10.1038/s41586-023-06122-4) reports two particles on 16 sites and a normalized Hall response 0.6(2). It is an engineered finite-size platform, not the thermodynamic translation-invariant setting of the theorem; do not equate it to a new test or fit response to it. Fractional anomalous Hall observations in moire MoTe2 and multilayer graphene are fermionic; the even-integral bosonic response formulas must not be applied directly. Nakamura et al. (2020) establishes a braiding readout precedent. Thermal edge equilibration is a separate apparatus variable; 2026 half-integer two-terminal thermal conductance in an integer Hall setup is an explicit warning against inferring exotic anyons from a conductance plateau alone. Known higher-central-charge and higher-Hall wavefunction extraction work already connects these observations; no novelty claim.

Proposed next investigation: choose a single gapped phase and independently characterize its symmetry action, background anyon and finite quadratic form without measuring the target electrical/thermal response; record witness ID, gap/symmetry evidence, fixed orientation and observation interface. Determine whether independently justified microscopic constraints eliminate invertible stacking (e.g. fixed admissible microscopic degrees of freedom, independently justified response bound); if not, report the residue class and NONIDENTIFIABLE_NO_PREDICTION for absolute response. Compare conventional topological EFT with any proposed independent arithmetic construction at identical information budget; a known anomaly prediction is a baseline, not a new law. No existing paper is assumed to establish an unmeasured property. No actual physical measurement, new discriminating observable or empirical holdout selected. FRONTIER-07 gated.

## FRONTIER-08 transfer to main agent
Use this as a negative control and design pattern for BRIDGE-02: a seemingly complete arithmetic invariant can constrain a physical quantity only modulo an independently invisible sector; a symmetry constraint may narrow the fiber but require additional independently fixed witness data. Test continuous and discrete ambiguities separately, and report invariant residues if forced rather than selecting a representative by convention. Do not treat response coefficients already encoded in K or input symmetry data as a novel prediction. Keep this track in docs/frontier and math/frontier, no edits to active README/bridge specification. Deliverables: exact fixture, result, source crosswalk and this note. No prior-art novelty certificate, standalone replay, or full Atlas regression.

## Primary references (adoption, not copied implementations)
- Wen and Zee, Phys Rev B 46,2290 (1992), https://doi.org/10.1103/PhysRevB.46.2290
- Cheng and Jian, Gauging U(1) symmetry in (2+1)d topological phases, https://arxiv.org/abs/2201.07239
- Senthil and Levin, Integer quantum Hall effect for bosons, https://doi.org/10.1103/PhysRevLett.110.046801
- Lu, Ran, Oshikawa, https://doi.org/10.1016/j.aop.2019.168060 ; https://arxiv.org/abs/1705.09298
- Kobayashi et al., https://doi.org/10.1103/PhysRevLett.132.016602 ; higher Hall conductivity https://arxiv.org/abs/2404.10814
- Bosonic optical-lattice experiment, https://doi.org/10.1038/s41586-023-06122-4
- MoTe2 experiment, https://doi.org/10.1038/s41586-023-06536-0
- Nakamura et al., https://doi.org/10.1038/s41567-020-1019-1
- Thermal equilibration, https://doi.org/10.1038/s41467-022-32956-z
- Half-integer two-terminal thermal conductance, https://doi.org/10.1038/s41467-026-69659-8
