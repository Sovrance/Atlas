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
