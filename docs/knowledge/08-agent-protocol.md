# 08 — Agent collaboration protocol
[Knowledge base](README.md)

At session start read root README, knowledge index, progress, candidate ledger and relevant work order; inspect latest main and open PRs. Record base SHA and claim a narrow work order before writing. Check for overlapping work; use a branch named research/<work-id>-<short-label> and additive files unless coordinating a shared edit. Do not rewrite history, overwrite another agent's work or move historical certificates. For shared file changes fetch latest blob SHA and reconcile, then use conditional update or PR.

Each handoff includes:
- Work ID, base/commit SHA, exact research question, assumptions and excluded cases.
- Source pins/licenses and what was actually read or executed.
- Mathematical proof or algorithm, inputs, exact/rational bounds or numerical error budget, falsifiers and controls.
- Commands, environment, actual output/receipt path, failures and unresolved obligations.
- Scientific verdict distinct from computation PASS, dependency requests and suggested next test.
- Data exposure declaration (known published target vs held-out vs not accessed).

PR review checks scope, consistency, target leakage, shared witness, independence and prior art. Integrator appends chronology, links candidate and evidence IDs, updates statuses and root README only when durable. Never represent a planned task as completed. Keep a record of negative results; old work is an archive not a deletion target. If permission or network blocks external adoption, record it and stop duplicate implementation unless a distinct blocker justifies it.

This is a repository-native knowledge system, not a live agent orchestration service. It does not launch agents or guarantee simultaneous work. A separate agent can read the same repository and choose an unclaimed work order.

## Mandatory preflight before every research continuation (2026-12-12)
User direction: always check published prior art AND the parallel research agent before deriving, implementing or selecting the next scientific task. Fetch current main HEAD, recent commits since last checkpoint, open PRs, relevant active branch heads and shared work orders; inspect actual changed notes/results and latest parallel-agent PR, not just titles. Record inspected commit/PR IDs, observed ownership, overlaps, adopted results and a distinct question. If remote access fails, state the gap; do not claim a live coordination check or infer uncommitted work. If overlap exists, reuse, review or coordinate rather than reproduce; do not change the other agent's work order without agreement. Before integration, refetch changed shared files and reconcile with latest versions; preserve parallel commits. Prior-art preflight: search exact problem, alternate terminology, primary papers, latest revisions, correction/status, published computations and source/license; audit theorem scope, assumptions and what is still unknown. Stop if established work answers the question or a candidate lacks independent physical discrimination. A targeted search is not novelty clearance. Every checkpoint must report both checks, remaining overlap risk and concrete new delta. 
