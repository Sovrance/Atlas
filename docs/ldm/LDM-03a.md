# LDM-03a — Which hidden states can share a representation?

The depth fitted to eight short chains failed on all ten longer chains. Exact refinement repaired all ten. Use the verifier as an acceptance test for future proposed abstractions. The fitted rule supplied no evidence of an advantage over classical refinement.

## Scope and coordination

Base 7320907422c55a45db7fa0d0727892a44d78d2fa includes merged #51. Preflight covered five recent commits, no open PRs returned, three prior LDM branches returned, root and knowledge index, progress, candidates, work orders, protocol, #51 report and code, and parallel #48 (head d11ab99) bounded-speed note and diff. No visible overlap. Private work was unavailable. Claimed research/ldm-03a-state-abstraction. [Protocol](LDM-03a-protocol.md) committed at 7237f9df498958796774ca8cee225de5232f1172 before execution. This is a same-author development split. No physical data, claim promotion or independent blind test.

## Established methods and project delta

- [Givan, Dean and Greig (2003)](https://www.sciencedirect.com/science/article/pii/S0004370202003764) study MDP equivalence and minimization. Adopt classical partition refinement as the full baseline.
- [Castro, Panangaden and Precup (2009)](https://ijcai.org/proceedings/2009/276) distinguish trace equivalence and bisimulation under partial observations. Retain joint observation and next-block probabilities.
- [Baisero and Amato (2021)](https://ijcai.org/proceedings/2021/299) document reward errors in predictive representations. Retain expected reward and stopping payoff explicitly.
- [Tiger specification](https://www.pomdp.org/examples/tiger.95.POMDP) via LDM-02b supplies the public control. A recent [restart POMDP preprint](https://arxiv.org/abs/2608.10936) treats a restricted restart structure. No assumption that general actions are restarts.

Targeted searches and abstracts, with the prior LDM-02b source review. No imported code or novelty clearance. The contribution is a checkable implementation of one shared partition across the existing fixed scenarios, including failure witnesses and policy replay.

## Certificate and limits

For a candidate partition, compare every state to its block representative in every model. Require equal terminal utility and, for each action, equal expected immediate reward and equal probability for every pair (destination block, observation). A failed equality returns the two state indices, model, field, action where applicable, and conflicting values. All calculations use rational inputs. LDM-02b defines availability and resource cost globally, so those and the observation labels, discount, horizon and stopping rules are unchanged. State-dependent permissions would require an additional equality check.

Sum prior mass over each block. Redirect the representative's edges to their destination blocks. For any fixed observation-history policy, induction starts with constant terminal utility within a block. At an action node the expected continuation is a sum over destination blocks and observations of their joint probability times the corresponding child value. Both that sum and expected immediate reward agree within each block. Thus the entire expected value vector agrees before applying a minimum or a nominal average. The policy tree uses unchanged observations and actions and transfers in either direction. Ties may produce different optimal trees.

Every split preserves any stable partition refining the current groups, since equality on finer destination groups implies equality after summing. Starting from terminal classes and splitting to a fixed point therefore yields the coarsest partition satisfying these checks. This sufficient criterion can retain more states than necessary for a particular horizon or prior. Repair only splits, so arbitrary oversegmentation can persist. The result covers unobserved rewards and linear expectation within each model. Reward distributions, risk-sensitive utility and observed reward feedback require stronger conditions.

## Discriminating results

The correlation test starts equally in two hidden source states. A probe chooses a fair destination bit. One source reports that bit and the other reports its complement. Both marginals are uniform. The joint distributions have disjoint supports. A policy guessing the destination after the probe earns 1/2. Replacing both sources with the truthful representative would predict 1. The verifier rejects this merge. In the actuator fixture, grouping by X passes the first model and fails the second on terminal payoff.

- Depth selection picked three rounds on lengths 2–5. On lengths 6–10 it proposed five blocks in every case, hiding delayed differences. All ten failed verification. Continuing to stability recovered 6–10 blocks from 12–30 shuffled states.
- Six small instances agreed with exhaustive enumeration of set partitions using separately coded pairwise sums. The correlation unit test checked a seventh.
- Across 24 problem/horizon combinations (10 chains, 12 Tiger, 2 actuator) and two objectives, all 48 value comparisons and 96 cross-evaluations of policies passed exactly. The original Tiger and actuator models retained all 2 and 4 states respectively. Triplicated versions reduced from 6 to 2 and 12 to 4. The extra states were engineered duplicates. This gives no estimate of compression on natural data or runtime improvement.
- Seven new tests and 24 earlier LDM tests passed locally on Python 3.12.16. No neural model trained. The fitted parameter was refinement depth alone. No external solver or independent review.

[Receipt](../../math/ldm/abstraction-results.json) records original count, reduced count, horizon and exact scores. Chain rows prepend length, copies, proposed block count and rejection flag. Replay from the repository root.

    cd math/ldm
    python -m unittest -q
    python abstraction_benchmark.py > /tmp/atlas-03a.json
    diff -u abstraction-results.json /tmp/atlas-03a.json

For a learned proposer, compare total proposal, verification, repair and planning time against stable refinement from scratch. Use independently sourced tasks with genuine redundant states. Track false splits as well as rejected merges. Retain full refinement if no end-to-end advantage emerges.
