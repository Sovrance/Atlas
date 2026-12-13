# 06 — Evidence and reproducibility
[Knowledge base](README.md)

| Claim ID | Evidence type | Artifact / verification |
|---|---|---|
| E-B01 | Analytic family proof + exact finite regression | [code](../../math/physical_bridge/map_identifiability.mjs), [receipt](../../math/physical_bridge/map-identifiability-result.json), prior remote-source replay |
| E-B02 | Analytic highest-weight proof + exact character/CRT regression | [code](../../math/physical_bridge/composition_gate.mjs), [receipt](../../math/physical_bridge/composition-gate-result.json) |
| E-B03 | Analytic rotation, centralization and theta-kernel arguments; exact symbolic spin-2 example | [proof and scope](../arithmetic-physical-bridge-v0.3.md); no new code run or empirical evidence |
| E-B04 | Analytic fixed-clock exclusion, minimax residual, and exact incidence identifiability proof | [v0.4](../arithmetic-physical-bridge-v0.4.md); no simulation, external proof replay or empirical evidence |
| E-P01 | Exact algebraic measurement design | [receipt](../../math/multi_projection/spectroscopy-contrast-result.json) |
| E-AD03 | Pinned upstream aggregate reaggregation | [receipt](../../math/multi_projection/external-inventory-audit.json), Python adapter on actual checkout not executed |

Run from repository root: node math/physical_bridge/map_identifiability.mjs and node math/physical_bridge/composition_gate.mjs; compare emitted JSON with committed receipts. Exact arithmetic and character checks do not require rounding bounds. Numerical claims in new work require independently justified truncation, rounding, conditioning and model errors. Keep source commit, dependency versions, commands, output hash and actual execution environment. Same-function replay is not independent implementation or formal proof.

Required claim fields: ID, precise statement and quantifiers, assumptions, source/consumer, candidate witness, map and calibration provenance, units, proof or certificate, falsifier, rival model, data split, error budget, scope and verdict. Separate statement fidelity, proof validity, model fidelity, empirical validity. Historical E-ladder/FORMAL, Groundstate and CDL constraints remain binding. Never change NO_PREDICTION based on a fit or a code PASS. No empirical or novel physics claim at present.

E-B05: [v0.5](../arithmetic-physical-bridge-v0.5.md), analytic graded-operator counterexample and conditional selection criterion; no code or empirical test.

E-B06: [v0.6](../arithmetic-physical-bridge-v0.6.md), exact polynomial and analytic asymptotic compatibility proofs; conditional on specified geometry, labeling and operator class, no independent formal check or simulation.

E-B07 / E-FH01: [v0.7](../arithmetic-physical-bridge-v0.7.md), analytic interval intersection and scoped commutator comparison; examples hypothetical, no numeric simulation or actual target data. Independent review and physical provenance outstanding.

E-FH02: [analytic finite-correlation certificate and counterexample](../frontier-notes/FRONTIER-HALL-02-correlation-certificate.md); no eligible bulk witness, numerical simulation, or experimental data analysis. Conditional on simultaneous covariance error bounds and certified weighted tails. Independent proof review outstanding.

E-FH03: [analytic weighted tail transfer](../frontier-notes/FRONTIER-HALL-03-mixing-tail.md), conditional on quantitative pair mixing and moments p>2; second-moment-only counterexample is pairwise, not a microscopic ground state. No numerical, experimental or independent proof replay.

E-FQC01: [analytic finite-window and precision controls](../frontier-notes/FRONTIER-QC-01-gap-label-audit.md); two scalar tolerance calculations checked in JavaScript using published interval; no spectral simulation, independent proof verification, or measurements. Known response only; no prediction release.

E-FQC02: [analytic conditional observation test](../frontier-notes/FRONTIER-QC-02-miniband-coherence.md); exact algebra and abstract two-band example, not a physically realized Chern matrix. No numerical simulation, measured data, independent proof review or certified approximation residual. Prior published displacement is not a holdout.

E-FQC03: [analytic kernel and perturbation conditions](../frontier-notes/FRONTIER-QC-03-geometric-drift-alias.md); exact integer-count argument and conditional Neumann estimate, no certified norm ratio or physical dynamical error. No simulation or independent proof replay; no new target prediction.

E-FCG01: [symbolic test and sensitivity audit](../frontier-notes/FRONTIER-CG-01-qed-coaction.md); exact conditional projection criterion and weight-five ambiguity, scalar approximate arithmetic only. No analytic five-loop expression, integral execution, independent proof review or new empirical result.

E-CP01: [prime-support covariance toy](../computational-substrate-frontier-v0.1.md), analytic positive-definiteness and gcd/product identity; exact integer JavaScript regression 10,000 ordered pairs, zero failures, P={2,3,5} equal weights. This is not a physical measurement or independent validation of a computational universe. CP-02–08 unexecuted conjectures.

E-CP-LINK: [v0.2 finite carry and joint covariance toy](../computational-substrate-frontier-v0.2.md); exact analytical consequences under declared classical assumptions; JavaScript checks 38/38 covariance numerators, 35/35 distinguishable phase pairs, 210/210 CRT tuples. No physical data, causal-break experiment, simulation of nature or independent proof replay. Ordinary engineering controls can realize the same signatures.

E-CP-RAC: [constructed toy and exact checks](../frontier-notes/CP-LINK-01-landau-clock.md); Landau partition controls B=2..12, third moments 251/251 and block carry distributions 39/39. Conditional probability identities only; no physical witness, independent proof replay or actual quantum dynamics simulation. B=12 invented for development.
