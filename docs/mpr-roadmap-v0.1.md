# MPR v0.1 — parallel research plan and pilot checkpoint
2026-12-12. Additive branch; no matrix edit. Read [genesis](mpr-genesis-2026-12-12.md). The current pilot is E0, not a verifier or formal certificate.

## Executed MPR-01/02
Run from repository root: `node math/multi_projection/validate.mjs`. Standard JavaScript BigInt, no packages. The function committed to the repository was executed in a JavaScript isolate before upload; the Node CLI wrapper and full Atlas regression suite have not been independently run. See [result](../math/multi_projection/pilot-result.json). No modification to main or existing source files.

Exact traces and Möbius inversion through length 8 agree with independent DFS enumeration and canonical rotation on triangle, path, triangle with tail and K4. K4 primitive counts at lengths 3–8: 8,6,0,12,24,18. Triangle and triangle-with-tail have the same non-backtracking trace sequence (the attached tree supplies no cyclically nonbacktracking walks), but different adjacency traces. A +1 corruption of trace(B^3) violates integral primitive counts and is rejected; a coherent +6 at multiples of 3 passes integrality but disagrees with independent enumeration. Thus algebraic consistency alone cannot validate a measurement.

The rook graph and Shrikhande graph are both strongly regular (16,6,2,2); the code verifies those parameters by common-neighbor counting. Their adjacency spectrum is 6 (1), 2 (6), -2 (9), following from A^2=4I+2J. Their non-backtracking spectra coincide by the Ihara–Bass identity for 6-regular graphs of the same order, det(I-uB)=(1-u^2)^(m-n) det(I-uA+5u^2 I). Finite adjacency trace equality through length 16 and non-backtracking traces through length 8 are also checked. Primitive counts length 3–8: 64,120,576,3168,11136,46800. A separate 4-clique count distinguishes them (8 versus 0), proving nonisomorphism. Within the stipulated candidate pair only, the count reduces ambiguity from two to one. This is not blind reconstruction, a general identifiability theorem or a new graph-theory discovery. Independent DFS enumeration was performed for the four small graphs, not the larger pair. No empirical or atomic data were used.

## Work orders and exit criteria
| Work order | Status | Next gate |
| --- | --- | --- |
| MPR-01 primitive composition | E0 pilot | Independent implementation, relabel invariance, exact determinant identity, randomized graph regression |
| MPR-02 hidden graph tomography | E0 pair control | Blind candidates, exhaustive small graph search, exact isomorphism quotient, held-out motif predictions |
| MPR-03 concentration | OPEN | Independent Slepian kernel vs CSO prolate operator; fixed cutoff/precision path and rank/resolution audit |
| MPR-04 resonance | OPEN | Quantum graph trace identity; held-out edge-length perturbations, matched random-matrix and independent model controls |
| MPR-05 entanglement and thermal | OPEN | Known finite tensor model, partial traces, independent observable predictions; entropy not counted twice |
| MPR-06 geometry | OPEN | Known graph/manifold spectral asymptotics, nonidentifiability, explicitly distinct continuum claims |
| MPR-07 parameter prediction | BLOCKED | CSO-03/04 shared algebra and independent QED comparison; dimensionless prediction with uncertainty |
| MPR-08 identifiability | OPEN | Define equivalence and joint observation map; theorem on declared class, constructive counterexamples |

## Next preregistration draft (not frozen, no confirmation sampling)
MPR-02b: graph class simple undirected connected graphs on n<=6; include separate 16-node adversarial pair. Enumerate labeled edge subsets then quotient by exact canonical form (exhaustive permutations acceptable for n<=6). Freeze graph generation, canonicalization, deterministic split and observation set before any holdout evaluation. Use adjacency traces through n and non-backtracking traces through 2m, preserving order/dimension. Group into equivalence classes; report candidate sizes before and after degree multisets, motif counts, rooted observables. Partition held-out targets (e.g. triangle counts may already be derivable from traces; exclude deterministic transforms). Return nonidentifiability for ambiguous cases. A unique candidate is only unique in the specified universe. Include relabeling, tail, coherent-corruption and shared-mathematics traps. Keep exploratory and confirmation results separate; no claim of novelty.

MPR-03a: use time-band concentration C on L2([-T,T]), kernel sin(W(x-y))/(pi(x-y)), diagonal W/pi, spectrum in [0,1] and trace 2TW/pi. Compute independent quadrature implementations with fixed TW grid, N grid, precision and error thresholds; record trace residual, eigenvalue uncertainty, rank at declared epsilon and resolution sensitivity. Compare with CSO quotient metric only after spelling out its domain and map. Include unrelated low-rank and matched-spectrum controls. No claim that the Weil and Slepian operators are identical without an explicit bridge.

MPR-04a: finite metric quantum graph, specified vertex scattering and rationally related or independently drawn edge lengths, held-out length interventions. Predict resonance shifts using the fixed operator rather than fitting each spectrum. Use same-symmetry random-matrix and separate-graph baselines. No actual physical claims until independent experimental provenance and measurement model are available.

## Concurrent integration
Work is additive under docs/mpr-* and math/multi_projection. Do not edit CSO work orders or shared README concurrently without coordinating with its agent. Use existing B1/B12/M1/M2/M7 and PIR only through declared interfaces after independent verification. No physical matrix promotion, Groundstate confirmation, or change to B13-CDL taint. The graph results are established mathematics exercised on finite fixtures; the next steps remain open.
