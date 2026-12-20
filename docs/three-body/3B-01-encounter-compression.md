# 3B-01 — Exact encounter compression and shift obstruction
2026-12-19. Status TOY_EXACT / NO_PHYSICAL_PREDICTION / INDEPENDENT_REVIEW_PENDING.
Base charter ff2b5980c95545dde11705692ebb81766d8f018a.

## Prior-art audit
Doron-Arad and Mossel, arXiv:2612.22767v1, pp. 3–7 and Eq. 16, https://arxiv.org/pdf/2612.22767v1. Authors' reduced encounter maps are approximate physical updates; the actual reduction includes diagonal translations and controls their errors. Read theorem/overview/discussion and block definitions; not full 147-page proof, Lean code unavailable in this inspection. Targeted searches for reciprocal shear integrability, product invariant, symplectic splitting and restricted computability; no identical isolated calculation located, not novelty clearance. Established birational maps and splitting theory overlap. Reference-only adoption of IAS15, JANUS and MFCS 2018 average-case results per charter. No external code imported or target measurements accessed.

## Exact coordinate reduction (isolated ideal maps only)
Let A(a,b)=(a,b+1/a), B(a,b)=(a-1/b,b). Work on nonzero a,b with all intermediate products nonzero; exclude singular boundaries even if a particular final map might extend there. Introduce z=ab. In coordinates (z,a):
A:(z,a)->(z+1,a);
B:(z,a)->(z-1,a*(z-1)/z).
Thus z is an integer walk starting at z0. For chronological word w, let N_A,N_B be letter counts; z_final=z0+N_A-N_B. Let c_v count B steps whose pre-step product is v. Then
a_final=a0 * product_v ((v-1)/v)^c_v,
b_final=z_final/a_final.
Proof by induction using the displayed maps. This preserves more information than letter counts but not the entire order: equal final z and equal B-edge histograms imply identical endpoints on the common admissible domain. Closed product walks act by scalar multiplication on a and reciprocal scaling on b, hence commute at a common fixed z when both paths are admissible. No statement that this is minimal or that all equivalent words have identical histograms.

For n consecutive AB blocks at fixed z0!=0,-1, a_n=a0*(z0/(z0+1))^n and b_n=b0*((z0+1)/z0)^n. BA has factor (z0-1)/z0 for a (z0!=0,1). Repeated squaring gives logarithmic arithmetic-operation count for this run, NOT logarithmic exact bit complexity: rational numerators/denominators can grow linearly in n bits. Do not assert efficient arbitrary succinct-word evaluation.

## Crucial obstruction: shifts
S_s(a,b)=(a+s,b+s) gives z'=z+s(a+b)+s^2. The shift depends on information beyond z; z-only arithmetic dynamics is not closed for s!=0. Example from (2,3): AB=(12/7,7/2), BA=(5/3,18/5), both product 6, but after S_1 products are 171/14 and 184/15 respectively. The paper's Eq. 16 incorporates nonzero translations between encounters. Deleting shifts destroys the reduction's essential logic; the exact identity is not a solution of the full reduced model or Newtonian gravity.

## Executed checks
Exact BigInt rational enumeration in JS isolate using verifier below: all binary words length 0..8 at initial states (2,3),(4,5),(1,2),(-2,3). Compared direct and histogram endpoints; excluded zero intermediate products, checked closed walks and shift counterexample. Result: {"checked":1780,"excluded":264,"closed_product_loops":361,"shift_after_AB":"171/14","shift_after_BA":"184/15"}. Replay: node math/three_body/encounter_compression.js (same verifier function, not a separately executed Node process). No trajectory integration, no numerical speed benchmark, no formal proof replay.

## Next
3B-02: search for independently bounded physical blocks admitting exact or approximate compression with shifts retained. Need source-derived error margins and a matched integrator; avoid toy-only expansion unless it answers a named blocker. 3B-03: separate fixed mass ratios with variable initial states from fixed complete initial state with time input; similarity scaling cannot change mass ratios. Audit prior art before deriving. No change to Atlas physical status.
