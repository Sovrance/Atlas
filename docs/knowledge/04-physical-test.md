# 04 — Physical observation and prediction protocol
[Knowledge base](README.md)

Development target PHYS-01: hydrogen 2S→nS, n=8,9,10. f_n denotes the corresponding transition frequency; F=f_(1S→2S) is independent calibration with covariance. D=(12544 f8−29160 f9+16625 f10)/(58329 F). The exact coefficients annihilate leading 1/n² and 1/n³ nuisance columns, not full QED. Source and rationale in [adoption protocol](../atlas-adoption-physical-prediction-v0.1.md), [exact receipt](../../math/multi_projection/spectroscopy-contrast-result.json).

Measured public frequencies are development data, not a prospective holdout. No frequencies have been numerically evaluated in BRIDGE-01 or 02a. Do not treat model values as measured residuals. The contrast is blind to both pure s=2 and s=3 candidates; supplementary observable must be fixed independently if needed to discriminate them.

Before prediction release: fix arithmetic-side structure, state labels, map, calibration, uncertainty, target-independent provenance, full conventional baseline and rival models; avoid constants adjusted with target data or propagate correlations. Compare actual frequency measurements, not derived Ritz differences as if independent. Obtain QED, recoil, relativistic, finite-size, hyperfine and covariance corrections. Distinct natural prediction needs genuinely future or sealed independent measurement. If no noncircular map, return NO_PREDICTION. No physical gate bypass.
