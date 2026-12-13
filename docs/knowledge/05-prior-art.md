# 05 — Prior art and adoption
[Knowledge base](README.md)

Full comparison: [MPR novelty/RH audit](../mpr-novelty-rh-audit-2026-12-12.md) and [adoption protocol](../atlas-adoption-physical-prediction-v0.1.md). Existing work is adopted for named blockers, not recreated for novelty.

| Source | Use / status |
|---|---|
| Bost–Connes (1995), https://doi.org/10.1007/BF01589495 | Arithmetic Hamiltonian and shifts; baseline |
| Connes–Consani–Moscovici, https://arxiv.org/abs/2511.22755 | Scaling spectra and prolate connection; historical comparator |
| Kastoris, https://zenodo.org/records/21906620 | Interval deposit CC BY 4.0 metadata audited; archive download blocked, internal licenses and replay pending |
| Connes–Kastoris, https://arxiv.org/abs/2612.11934 | Corrected trial form-energy theorem, statement audit; no finite gap certificate imported |
| Askianakis, https://arxiv.org/abs/2612.00887 | 58 selected proof operations, reference-only; independent aggregate reaggregation |
| Hydrogen symmetry review, https://doi.org/10.3390/sym12081323 | Ideal SO(4) shell representation, conventional baseline |
| SU(2) representation theory, https://doi.org/10.1093/acprof:oso/9780199662920.003.0004 | Highest weights and Clebsch–Gordan |
| Bullis et al., https://doi.org/10.1103/lgl2-6cb8 | Public development spectroscopy source, not holdout |

Inventory pinned upstream revision 5368c189c53ad0b3e8dde49133a58ae754a31fa1; [receipt](../../math/multi_projection/external-inventory-audit.json). 58 selected operations, 48 historical whole-operation precedents, 10 constituent-only, 52 author-classified derived, 5 open, 1 scope corrected. Not an independent re-adjudication or Lean replay. No redistribution license established; do not vendor raw data. Reuse source IDs and pins, not copied prose.

Next source audit: oscillator/metaplectic representation and Howe duality, real vs p-adic/global factors, theta correspondence. Locate exact theorems and licenses before incorporating code. Search for direct prior art on CRT/Spin(4) comparison before claiming novelty; current obstruction is an elementary application of established facts.

## BRIDGE-02b-R source audit
[Detailed source crosswalk and proof](../arithmetic-physical-bridge-v0.3.md): Fock 1935 DOI 10.1007/BF01336904; modern unitary shell map Theorem 1.14 DOI 10.1007/s00023-025-01596-6; Basile et al. Howe dual pairs DOI 10.1007/JHEP09(2020)020; quaternion Hecke action on SO(3) DOI 10.1007/s00209-020-02635-0 §6; LPS DOI 10.1002/cpa.3160390710; orthogonal modular forms and theta transfer PMC9583295. Reuse established results; no generic reimplementation. Source audit is targeted, not exhaustive novelty determination. The unresolved question is independently chosen physical dynamics, not the existence of common mathematical representations.

## BRIDGE-02b-I2 source audit
[Checkpoint v0.4](../arithmetic-physical-bridge-v0.4.md) adopts Marcolli–Tabuada (arXiv:1411.3223), Connes–Rovelli (DOI 10.1088/0264-9381/11/12/007), Maclay (DOI 10.3390/sym12081323), Burgarth–Yuasa (DOI 10.1103/PhysRevLett.108.080502), and established Coulomb partition divergence/Planck–Larkin literature (DOIs 10.1002/ctpp.70001, 10.1002/ctpp.70009). Do not reinvent modular time or generic quantum system identification. Scoped applications are not established novel theorems.

I3 source audit: Maclay DOI 10.3390/sym12081323 §§2.2,4.2,6 and D'Hoker–Kaidi DOI 10.1017/9781009457521.013. See [v0.5](../arithmetic-physical-bridge-v0.5.md). Targeted search only.

I4 adopts Branson–Ørsted arXiv:math/0506047, Chang–González arXiv:1003.0398, conformal fractional spectral formula DOI 10.1112/jlms.70366 Eq. (2.7), Fock map DOI 10.1007/s00023-025-01596-6, and Steklov survey DOI 10.1007/s13163-023-00480-3. [v0.6 source audit and compatibility proof](../arithmetic-physical-bridge-v0.6.md). Targeted search only; no novelty claim.

I5/HALL-01 adopts Greenfield–Marcolli–Teh arXiv:1305.5492, Chamseddine–Connes arXiv:hep-th/9606001, Onishi–Fu DOI 10.1103/PhysRevX.14.011052 and 10.1103/PhysRevLett.133.206602, and existing Lu–Ran–Oshikawa constraints. [v0.7 audit and conditional criterion](../arithmetic-physical-bridge-v0.7.md). No external code or proof reproduction, no priority claim.

HALL-02 adopts Onishi–Fu arXiv:2406.18654v2 Eqs. (5),(6),(12), Appendix B Eq. (25), and DOI 10.1103/PhysRevResearch.7.023158. Experiment/platform audit: Nature DOI 10.1038/s41586-023-06122-4; arXiv:2606.12409; DOI 10.1103/51m8-3rk4; arXiv:2608.24013; DOI 10.1103/bmbj-sycw. See [source crosswalk](../frontier-notes/FRONTIER-HALL-02-correlation-certificate.md); no novelty clearance, no full external proof replay. Known Hall outcomes are not a blind holdout.

HALL-03: [source audit](../frontier-notes/FRONTIER-HALL-03-mixing-tail.md) adopts Hastings–Koma, Nachtergaele–Sims, Kuwahara–Saito arXiv:2103.11592, Rio (1993) and the 2026 occupation concentration result DOI 10.1038/s41467-026-72404-w. Recent Laughlin gap work arXiv:2610.12700, 2610.18854, 2611.17871 reviewed at abstract level; no bound transferred across models. No novelty clearance.

QC-01: [source crosswalk](../frontier-notes/FRONTIER-QC-01-gap-label-audit.md), Borgnia–Faust arXiv:2112.06869v3 (reported verified theorem; no local Lean replay), Borgnia–Faust–Li arXiv:2610.42120, Figueras–Puig DOI 10.1016/j.cnsns.2025.109407, Dareau DOI 10.1103/PhysRevLett.119.215304, Marsal et al. arXiv:2506.15575v2. Do not duplicate gap opening, gap labeling, RG scaling or published diffraction proposal. No novelty clearance.

QC-02: [source crosswalk](../frontier-notes/FRONTIER-QC-02-miniband-coherence.md), Yang et al. DOI 10.1073/pnas.2411793121; eLight DOI 10.1186/s43593-025-00095-9; Xu–Yao DOI 10.1103/dp19-2r4z (2026); nonlinear DOI 10.1103/bx22-5rzk; finite waveguide experiment DOI 10.1103/vxx3-l3h4; Floquet proposal arXiv:2606.02489; finite-rate deviations DOI 10.1103/PhysRevLett.120.106601. No claim of new arithmetic drift law. Full 2024 supplement and 2026 geometric theory comparison outstanding.

QC-03: [source audit and conditional alias bound](../frontier-notes/FRONTIER-QC-03-geometric-drift-alias.md). Xu–Yao arXiv:2512.02518v2 §§II–IV, Appendices B/C, DOI 10.1103/dp19-2r4z, already supplies the averaged-Chern drift mechanism in its effective regime. Yang et al. arXiv:2412.18244v1 main text accessed; 2024 SI PDF inaccessible. Related multidrive lattice/interference prior art arXiv:1612.02143, PRB 107 085141 and DOI 10.1088/0256-307X/42/6/060601. No novelty clearance or reproduced numerical calculations.

CG-01: [source audit](../frontier-notes/FRONTIER-CG-01-qed-coaction.md). Brown arXiv:1512.06409, Panzer–Schnetz arXiv:1603.04289, Schnetz arXiv:1711.05118 Table 1 and Remark 2, Caron-Huot et al. DOI 10.1007/JHEP09(2019)061, Borinsky–Schnetz DOI 10.1007/JHEP08(2022)291. Five-loop numerical results DOI 10.1103/PhysRevD.110.036001 and 10.1103/PhysRevD.111.L031902; former discrepancy resolved. No duplicate integral calculation or claim of novelty.

Computational-substrate adoption: [five-construction comparison and collision scan](../computational-substrate-frontier-v0.1.md). Connes–Consani arXiv:2606.06604; Gubser et al. arXiv:1605.01061; Hung–Li–Melby-Thompson arXiv:1902.01411; Chamseddine–Connes arXiv:hep-th/9606001; Doplicher–Roberts DOI 10.1007/BF02097680; Brown arXiv:1512.06409 and Schnetz arXiv:1711.05118. Simulation-specific tests, discrete-scale invariance, quantum error correction, process tensors, Ramanujan signal analysis and correlated noise are existing prior art. Reference adoption only; no full proof replay, vendoring or originality clearance.

Computational-substrate v0.2: [architecture families and CP-01–08 pruning matrix](../computational-substrate-frontier-v0.2.md). Adds Wolpert DOI 10.1088/2632-072X/ae1e50, QCA arXiv:1904.12956, complexity arXiv:2009.07450 and 2606.20927, correlated-noise DOI 10.1038/s41467-025-67313-3, 2026 prime-radix report DOI 10.5281/zenodo.21901664 (independent report; peer review/replay not verified), classical DDS/fractional-N carry prior art. Targeted literature scan, not exhaustive or independent verification.

CP-LINK-01: [source crosswalk](../frontier-notes/CP-LINK-01-landau-clock.md); adopt Landau function DOI 10.5802/jtnb.644, established non-Gaussian noise spectroscopy DOI 10.1103/PhysRevLett.116.150503 and 10.1038/s41467-019-11699-4, optical ratio network DOI 10.1038/s41586-021-03253-4, conventional scalar clock coupling DOI 10.1103/PhysRevD.91.015015 and 10.1103/PhysRevLett.130.253001. No novelty clearance, no duplicated large Landau computation or clock experiment.
