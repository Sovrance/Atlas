# LDM-01 development receipt and next gates
## Executed experiment
Python 3.12.16 standard library only. Training 160 generated states (seed 1801), 640 query targets, 400 full-batch gradient steps; test 200 different generated states (seed 2801), evaluated again under paired world/action/query order permutation. Holds out samples, NOT generator families. Initial development used separate shifted seed 3801 and produced similar qualitative result; changed to paired seed after inspecting initial output to isolate representation shift, sorted random choices to remove accidental order effect, added minimax-regret baseline. This is an exploratory corrected protocol, not a preregistered confirmatory experiment. Exact reference uses supplied models; train/test utilities and generated likelihoods constructed from same rule family. No external data or real decisions.

Four latent worlds (decision bit and independent nuisance bit), four queries (two each type), three utility options (two competing and defer), query cost and prior interval vary. Deliberately misleading high-entropy nuisance queries. Exact reference evaluates 39 policies; top-1 baselines evaluate 12, including stopping. Features and ranker-training work excluded from counts; no speedup or equal wall-clock claim. All methods receive same underlying state and eligible query/actions; raw ranker discards utility in features whereas structural uses it, so contrast is feature/capability ablation, not isolated architecture superiority. No chance of an oracle score being exceeded on its own objective by restricted exact search. Mean worst utility = episode mean of min across the two priors. Regret = episode mean of max over priors of per-prior best policy value minus chosen policy value, not regret relative to omniscience. The nominal/robust/minimax objectives differ; evaluation includes both. Intermediate dimensionless units only.

| Method | Mean worst utility IID | paired permutation | mean max-prior regret (permuted) | evaluated policies |
|---|---:|---:|---:|---:|
| Exact maximin | .53425 | .53425 | .136625 | 39 |
| Exact nominal | .509425 | .509425 | .126350 | 39 |
| Exact minimax regret | .510900 | .510900 | .120875 | 39 |
| No-query maximin | .02950 | .02950 | .622125 | 3 |
| Random top-1 | .22500 | .22500 | .440375 | 12 |
| Entropy top-1 | .20650 | .20650 | .459625 | 12 |
| Covariance-minus-cost top-1 | .53425 | .53425 | .136625 | 12 |
| Learned raw top-1 | .53400 | .26850 | .399125 | 12 |
| Learned structural top-1 | .53400 | .53400 | .136875 | 12 |

Exact and learned structural semantic policy/value permutation matches 200/200 in each presentation. Learned structural reaches 0.00025 mean gap to exact maximin but simple covariance heuristic reaches zero. Thus no learned advantage in this regime. Raw ranker fails under reorder; this is expected for order-sensitive features and not evidence that neural networks generally fail. No new domain transfer. The nominal and minimax-regret policies have lower mean max-prior regret than maximin; report objective tradeoff rather than claiming robust universally wins. Probability exploration here is exact conditional enumerated belief sets: no empirical calibration. No statistical superiority tests; 200 sampled instances from one generator, paired versions are not independent. JSON receipt records the learned weights and metrics.

Nine unit tests: discrimination (nuisance higher MI but zero robust value; signal net 7/10), exact and feature permutation checks over all 24 orders of one fixture, posterior update, invalid priors/actions/budget, impossible observation, no-value negative control, invalid observation kernel/outcome, no eligible query and invalid ranker dimensions, and misspecified sensor polarity (selected policy actual payoff -9/10 when likelihood reversed). Last test shows model-scope failure not a runtime detector. Initial permutation test had incorrect reference query (unpermuted); fixed test to reference transformed query, then passed. No independent implementation or CI verified. Replay in checkout:
    cd math/ldm
    python -m unittest -v
    python benchmark.py > /tmp/ldm-results.json
    diff -u results.json /tmp/ldm-results.json
Floating-point ranker weights/entropy may vary by interpreter/platform; rational values exact inside named model; JSON rounds summary metrics to 8 decimal places. Exact candidate counts exclude scoring used to choose candidate queries.

## Falsifiable hypotheses / prospective gates
Gates below for LDM-02+ are proposed and must be committed before independent holdout execution. No passing one toy gate releases a larger model.
| H | Comparative test and success gate | Failure decision |
|---|---|---|
| H1 representation invariance | Paired semantic reorderings and unseen compositional graph relabelings; exact semantic value 100% for lossless changes; learned policy regret increase <= .01 normalized utility; compare equivariant/set-encoder and classical abstraction. | Reject or narrow representation. Toy passes only sanity check. |
| H2 decision-sensitive unknown-space exploration | Multiple independently authored tasks with nuisance and decision-changing aliases, some queries useless, some costly; matched query budgets; compare goal-directed VOI, GoBOED when applicable, robust planning, entropy and random. >= 10% relative regret reduction vs strongest nonoracle equal-cost baseline, paired 95% interval excluding zero. | No learned advantage if only beating entropy; current toy fails strong-baseline gate. |
| H3 problem-space transformation | Compare against exact optimization or CP-SAT/MILP, preserve exact feasible solution set or bound error; >= 20% measured median time/compute improvement at <= 1% normalized regret increase, including encoding cost. | No scale-up if gain vanishes under total compute. |
| H4 action-space expansion | Matched generation budget, holdout tasks where no initial action is adequate and where expansion cannot improve; independently verify every proposed action, zero hard-constraint violations, >= 10% relative regret reduction versus classical generation/search. | Unknown if no feasible action synthesis/certificate. |
| H5 cross-domain transfer | Hold out whole generator families (diagnosis, resource allocation, scheduling, combinatorial search), train frozen structural models vs equal-budget fine-tuned and classical competitors; >= 10% relative regret reduction on at least two independently specified domains, preregistered confidence intervals with correction for multiple comparisons; no major degradation on others. | No general-intelligence or transfer claim. |
| H6 probability learning | Independent realized outcomes, Brier/log loss and calibrated coverage across ID/OOD, report sample sizes and coverage; noninferior proper score to best calibrated baseline while improving decision regret; model mismatch detection on deliberately omitted hypotheses. | Abstain rather than manufacture probabilities; no deployment. |

## Next action
Independent reviewer should author richer family with nonlinear utility, correlated nuisance, ambiguous likelihood and sequential query choices. Freeze generators, training budget and acceptance metrics before exposing sealed test seeds; include regimes where each hypothesis predicts different outcomes. Audit GoBOED/GO-CBED and POMCP full methods/code/license, adopt rather than reproduce. Compare exact small reference vs classical cost-sensitive pruning, learned set encoder and amortized query model at equal total compute. If covariance remains optimal or exact search cheap, stop LDM learning on that family; don't add complexity. Only after positive evidence move to action generation and probability model training. No physical target data accessed; no new physical prediction or standard change.
