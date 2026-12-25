# ATLAS — Arithmetic to Physical Reality

**Computational substrate conjectures: an independent route to new physical predictions.**

Atlas investigates whether arithmetic and natural physical systems can be understood as representations of a shared mathematical structure. The common structure is a hypothesis, not an established fact. Our scientific goal is to derive a previously unknown property of physical reality without using the target measurement to construct or calibrate the prediction.

## New exploratory direction — computational substrate

[Computational substrate frontier v0.2](docs/computational-substrate-frontier-v0.2.md) is the controlling exploratory roadmap following the 2026-12-13 user-directed pivot. Provisionally assume arithmetic and physical reality are outputs of an unknown computational/compositional process; this is a hypothesis, not established evidence of simulation. Generate bold architecture-specific conjectures, derive reproducible observables and compare ordinary physical alternatives. An observationally equivalent implementation cannot be distinguished from within. Adopt five reference constructions (absolute arithmetic geometry, p-adic holography, spectral geometry, categorical reconstruction and motivic coaction) by source reference with explicit scope. CP-01 gives an exact toy prime-support covariance identity; CP-02–08 are speculative, not empirical findings. Existing validation gates and prior negative results remain binding. CG-02 and parallel NIS-02 retain their gates.

### Conjecture dependency puzzle

The [v0.2 prior-art and dependency audit](docs/computational-substrate-frontier-v0.2.md) tags all eight broad ideas with existing research. Conditional main chain: finite coarse phase register + exact reversible increments → hidden carry state → rational prime cycles → prime-support covariance → shared-readout cross-covariance, with each extra assumption explicit. Ordinary digital accumulators realize the toy; no physical discovery. Standalone CP-04 prime-radix scale searches overlap published work and a 2026 independently posted report; no null-result certification claimed. CP-06b remains parallel-owned. CP-LINK work orders prioritize a common independently calibrated physical witness rather than independent speculative fits.

### Constructed candidate: recurrence-maximizing arithmetic clock

[CP-LINK-01](docs/frontier-notes/CP-LINK-01-landau-clock.md) adds a speculative recurrence-maximization principle to the dependency puzzle. Established Landau optimization selects prime powers at fixed additive register cost; the same carry signal determines covariance, higher moments and ideal phase revival. A local scalar modulation of alpha could couple to independently known differential optical-clock sensitivities. This is a toy architecture, not measured physics. Next: independently justify the cost, update scale and coupling; ordinary scalar fields and digital electronics remain competitors. CP-06b stays parallel-owned.

## The primary research objective

Derive an explicit arithmetic-to-physical map. It must connect independently justified mathematical objects to physical observables, preserve specified structure, and make a falsifiable prediction beyond an engineered or fitted correspondence.

```mermaid
flowchart TD
 A["Arithmetic: primes, integers, operators"] --> C["Candidate shared structure"]
 C --> M["Independently justified map"]
 M --> P["Dimensionless physical prediction"]
 P --> V["Independent empirical test against conventional theory"]
 V --> R["Supported, rejected, or unresolved"]
```

## Knowledge base

**[Start here — Atlas research knowledge base](docs/knowledge/README.md).** Nine indexed pages preserve the mission, research chronology, candidate ledger, physical test, prior art, evidence, work orders and agent handoff protocol. Other agents should read these pages before choosing a parallel work order; chat history is not required.

## Current research

[Computational substrate frontier v0.2](docs/computational-substrate-frontier-v0.2.md) controls new conjecture exploration. The [arithmetic-to-physical bridge specification v0.1](docs/arithmetic-physical-bridge-v0.1.md) remains the conditional validation roadmap for a selected bridge; previous scoped results are preserved.

| Work order | Objective | Status |
|---|---|---|
| BRIDGE-01 | Test initial arithmetic-to-Coulomb map and its identifiability | Executed; NONIDENTIFIABLE_NO_PREDICTION |
| BRIDGE-02a | Test arithmetic shell multiplicity and diagonal Spin(4) composition | Executed; direct equivariant tensor map excluded |
| BRIDGE-02b | Independently constrain map, composition and representation | Primary active research |
| BRIDGE-03 | Derive a dimensionless prediction and certify uncertainty | Gated on BRIDGE-02 |
| BRIDGE-04 | Test a precommitted new prediction with independent evidence | Gated on BRIDGE-03 |
| ADOPT | Audit and reuse external results for specific blockers | Active dependency discipline |

### First result: an explicit candidate is not yet a physical explanation

The standard arithmetic Hamiltonian has eigenvalues log(n). The spectral function -E* exp(-2 H_A) reproduces ideal Coulomb bound energy values -E*/n². But arithmetic multiplication and monotonicity permit every binding law n^(-s), s>0; the exponent 2 is not forced by these assumptions. Further, the standard arithmetic representation has one state per n while the spinless Coulomb bound shell has n² states. Matching energy values does not establish unitary equivalence or natural physical origin.

The [exact map verifier](math/physical_bridge/map_identifiability.mjs) and [executed receipt](math/physical_bridge/map-identifiability-result.json) show that even after common reference-frequency calibration, admissible maps give different values of the proposed spectroscopy contrast. The current verdict is **NONIDENTIFIABLE_NO_PREDICTION**. No measured target frequencies were used.

```bash
node math/physical_bridge/map_identifiability.mjs
```

### Second result: matching dimensions is not matching composition

[BRIDGE-02a specification v0.2](docs/arithmetic-physical-bridge-v0.2.md): CRT shells of rank r have dimensions n^r and multiply by tensor product at coprime labels. Rank two matches ideal hydrogen shell dimensions but is not independently selected. Standard diagonal Spin(4) tensor composition cannot identify the product with a single shell at nm: the highest-weight difference is (n−1)(m−1)>0. Exact character and CRT checks passed for 34 coprime pairs, including 1,647 coordinate checks. [Code](math/physical_bridge/composition_gate.mjs) · [receipt](math/physical_bridge/composition-gate-result.json) · [pinned replay](math/physical_bridge/replay-v0.2.json). This excludes the specified composition, not every bridge. No measured target input or novel physical prediction.

### Third result: shared representation does not select physical dynamics

[BRIDGE-02b-R checkpoint v0.3](docs/arithmetic-physical-bridge-v0.3.md) adopts Fock's published unitary bound-shell map to S³ ≅ SU(2) and established quaternionic harmonic analysis. Normalized rational quaternions give an arithmetic group action, but finite-support left convolutions commute with all physical rotations on the full bound sector only if supported on the center ±1. Canonical conjugation averaging restores rotational symmetry but generally loses multiplicative operator composition; centered scalar harmonic theta channels also erase all odd-degree shells. These are scoped analytic consequences of established theory, not new physical predictions. The unresolved task is independent selection of a physical time generator, observable and coupling. No target frequencies accessed.

Next: global automorphic transfer and symmetry compatibility, independently selected dynamics and alternative composition; see [work orders](docs/knowledge/07-work-orders.md).

### Fourth result: arithmetic time is not atomic time

[BRIDGE-02b-I2 checkpoint v0.4](docs/arithmetic-physical-bridge-v0.4.md) adopts published Bost–Connes dynamics, modular time and quantum system identification. Direct fixed-clock covariance of multiplicative shifts forces logarithmic energy increments, incompatible with bounded Coulomb energies. A time-rescaling alternative admits every positive exponent. Shell-preserving arithmetic observables and their dynamics cannot identify inter-shell energy offsets. For the frozen PHYS-01 contrast, exact incidence analysis requires the four participating shells to be linked by independent energy relations in the stated observation model. Next: independently specified arithmetic degree-changing operators and their physical transformation laws, not additional shell-preserving Hecke computations. NO_PREDICTION; no target frequencies used.

### Fifth result: cross-shell ladders alone do not select energy

[BRIDGE-02b-I3 v0.5](docs/arithmetic-physical-bridge-v0.5.md): fixed graded operators leave H=f(N) free. A source-derived binding ratio b(2) would select the multiplicative family, but none has been established. Stop generic ladder calculations; seek independent dynamical identities.

### Sixth result: conditional selection of a geometric operator

[BRIDGE-02b-I4 v0.6](docs/arithmetic-physical-bridge-v0.6.md) adopts published conformal fractional spectral formulas. Exact arithmetic multiplicativity selects the order-one primitive on round S³ and, within the stipulated family and shell labeling, the auxiliary sphere dimension three. An independently imposed inverse second-order locality condition would select the known inverse-square spectrum. However, physical locality does not establish that auxiliary condition, and the physical power/coupling remains free. No new physical prediction; do not expand this family without independently justified energy-map input.

### Seventh result: freeze hydrogen, test discrete response identification

[BRIDGE-02b-I5 / FRONTIER-HALL-01 v0.7](docs/arithmetic-physical-bridge-v0.7.md) adopts existing arithmetic spectral triples and the spectral action. Neither independently selects the physical energy power; hydrogen is now a development control, reopened only for an independent dynamical principle. The parallel topological-response residue can be intersected with a published longitudinal optical-weight bound to test conditional unique Hall-response identification without a Hall measurement. No real sample or new physical law established; BRIDGE-03/04 remain gated.

### Current frontier: independent Hall-response witness

[FRONTIER-HALL-02](docs/frontier-notes/FRONTIER-HALL-02-correlation-certificate.md) audits 2023–2026 cold-atom fractional Hall research. No eligible prospective witness identified. Reuse the published quantum-weight bound and obtain a conditional finite density-correlation certificate with explicit tail and finite-size error requirements. Finite momentum-grid samples alone do not certify the long-wavelength coefficient. [HALL-03](docs/frontier-notes/FRONTIER-HALL-03-mixing-tail.md) adopts Rio's inequality to transfer bounded-projection clustering and occupation moments into a certified weighted tail. No eligible same-witness state identified; pause generic Hall certification pending a named independent witness. No new physical prediction or BRIDGE-03/04 release.

### Physical test: hydrogen spectroscopy

The development observable uses the 2S–8S, 2S–9S and 2S–10S transition frequencies, with the 1S–2S frequency as the reference. The exact contrast cancels the leading inverse-square and inverse-cube model contributions; it does not cancel full QED. See [protocol](docs/atlas-adoption-physical-prediction-v0.1.md) and [exact contrast](math/multi_projection/spectroscopy-contrast-result.json). Published measurements are development data, not prospective blind confirmation. A genuinely new prediction requires a sealed or future independent test with calibrated uncertainty.

### Quasiperiodic reconnaissance

[FRONTIER-QC-01](docs/frontier-notes/FRONTIER-QC-01-gap-label-audit.md) adopts established gap labeling, reported October 2026 dry almost-Mathieu gap opening, and published interval certificates. Finite-window observations cannot certify irrationality; finite-precision gap labels require independent complexity bounds. No eligible novel physical target; no duplicate gap-opening calculation. Parallel PR #41 reviewed; F10c stays with the parallel stream. QC-02 gated on an independent discriminating target.

A subsequent [QC-02](docs/frontier-notes/FRONTIER-QC-02-miniband-coherence.md) audit identifies a published photonic-quasicrystal conjecture: approximate equal miniband populations alone cannot justify the coherent Chern-matrix expectation. The conditional error budget amplifies aggregate population error by q². No claim of an experimental discrepancy; QC-03 gated on the original supplement, newer geometric-drift theory, and independent data.

[QC-03](docs/frontier-notes/FRONTIER-QC-03-geometric-drift-alias.md) adopts Xu–Yao's published geometric-drift mechanism rather than repeating it. Momentum-equivalent scattering paths in rational approximants may have distinct temporal phases; an exact kernel criterion and conditional finite-order/tail bound delimit the reduction. No new physical prediction; QC-04 paused pending an independent discriminating witness. Parallel PR #42 reviewed and preserved.

### Cosmic-Galois reconnaissance

[CG-01](docs/frontier-notes/FRONTIER-CG-01-qed-coaction.md) adopts the published conjecture restricting low-weight motivic conjugates in the electron magnetic anomaly. A precise symbolic test and remaining coefficient ambiguity are recorded. The former five-loop numerical discrepancy was resolved in 2025; no new prediction or independent analytic expression has been obtained. CG-02 is gated on an untested, independently computed expression with valid scope. Parallel NIS-02 remains separate.

## Research discipline

- Mandatory at each continuation: inspect current main, recent commits, open PRs and parallel-agent work orders; conduct source-based prior-art audit; record overlap and distinct delta. See [agent protocol](docs/knowledge/08-agent-protocol.md).

- Adopt established mathematics and licensed external implementations instead of duplicating them.
- Require a common witness, fixed observation maps, independent calibration, explicit assumptions and rigorous error bounds.
- Test conventional QED and rival models with equivalent information budgets; rule out target leakage and arbitrary spectral interpolation.
- Separate statement fidelity, proof validity, model fidelity and empirical validity. Existing verification gates and historical assumption taints remain binding when evidence is reused.
- If a map is not independently determined, return NO_PREDICTION. Do not interpret a numerical coincidence as a discovery.

The [adoption protocol](docs/atlas-adoption-physical-prediction-v0.1.md) links external research, the pinned proof-operation inventory, licensing decisions and unresolved replay requirements. External certificates are not Atlas-local certificates until independently verified.

## Historical research

Earlier Constant Atlas, RH/Weil, CSO, MPR, Groundstate and benchmark programs are archived as research history and reusable infrastructure. They are no longer separate active discovery roadmaps. [Historical research archive and pinned pre-reset README](docs/legacy-research.md). Prior source, certificates and negative results remain intact.

## Scientific status

No common arithmetic-physical object has been established. No new physical constant or property has been predicted or empirically confirmed. Atlas succeeds when an independently reconstructed structure yields a novel, quantitative and independently verified physical consequence.

## ATLAS-3B — Three-body computational dynamics
[Research charter](docs/three-body/README.md). User-directed parallel stream: adopt the reported 2026 PSPACE-hardness result, investigate restricted arithmetic/operator compression and fixed-parameter complexity, and benchmark against established integrators. No new physical prediction; existing frontier gates remain binding.

### Applied engineering: ATLAS Architecture Explorer
[AAE v0.2](applied/aae/README.md): scoped exact finite-field architecture audit, AAE-01–14 reference modules, 602 original and 1,109 extended grouped checks including independent SymPy/HiGHS comparisons; synthetic CLI example. Integrated workflow demonstrated, general performance/novelty not established. [CP-122](docs/frontier-notes/CP-122-recurrence-geometry.md): fixed arithmetic recurrence does not uniquely select register cost or geometric spectra; no physical prediction.
