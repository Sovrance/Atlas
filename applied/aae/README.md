# ATLAS Architecture Explorer — exact linear pilot v0.2

**Verdict:** validated reference implementation, not a production system or a new mathematical theorem. This pilot deliberately restricts architecture semantics to finite prime-field linear constraints in fixed labeled coordinates. One shared representation provides an end-to-end audit across configuration changes, observability, migrations and hypothesis discrimination.

## Run
From this directory:
```sh
python benchmark.py
python validate_extended.py   # SymPy 1.14.0, NumPy 2.3.5, SciPy 1.17.0
python explorer.py example.json
```
Core and CLI are standard-library only. The benchmark requires the three listed libraries. See [protocol](EXTENDED_PROTOCOL.md), [actual receipt](extended-results.json), [example receipt](example-result.json), and [previous validation](VALIDATION.md). Inputs are integer rows, prime modulus, integer nonnegative sensor costs. All rows and transformations use column-state convention. An empty matrix represents zero rows of explicitly supplied width. Legacy compile_change and architectures are exhaustive and unbounded; use bounded_change and synthesize for user-sized experiments. Prime testing uses trial division, not a scalable cryptographic primality test.

## Implemented modules
| ID | Result and exact scope |
|---|---|
| 01 | analyze, rref, kernel: rank, dual basis, sector/fiber counts |
| 02 | architectures: all RREF check spaces with fixed coordinate labels; not equivalence modulo coordinate changes |
| 03 | bounded_change: min Hamming support with requested nonzero coordinate value, lexicographic tie-break; exponential nullity |
| 04 | blind: ker(C) intersect ker(P) |
| 05 | sensors: minimum-cost scalar independent observations of blind space, or impossible |
| 06 | comparison: dims, intersection and subspace distance; compare row spaces, not arbitrary semantic architectures |
| 07 | migration: exact D T = F C and kernel(C) intersect kernel(T); validity does not imply injectivity or surjectivity |
| 08 | dynamic: stacked P A^t, t=0..n-1 by default, checked invariant domain; finite horizon optional |
| 09 | synthesize: labeled check spaces of requested rank and minimum kernel weight; zero kernel vacuously qualifies; bounded exhaustive |
| 10 | discriminate: two fixed dynamics, same initial state in ker(C), aligned channels; return first nonzero difference witness among 2n times or all-time equivalence |
| 11 | certificate and verify_certificate: scalar sensor plan, cost and impossible witness, independently exhaust subsets and ambient states under stated limit; not a general scalable proof system |
| 12 | reconstruct: maximal annihilator of sampled moves; only equals true constraints when samples span reachable move space |
| 13 | stabilizer: prime-dimensional Pauli labels, commutation obstruction, rank and conditional logical qudit count; phases, circuit realization and noise not modeled |
| 14 | separate: exact minimum-cost experiment subset separating deterministic fixed-prediction rows, or undistinguishable pairs; bounded exponential |
 
## Why the algorithms are correct (within scope)
For C:F_p^n -> F_p^m, rank-nullity gives p^r sectors and p^(n-r) states per populated fiber. Rows in RREF uniquely identify labeled constraint spaces. Nullspace enumeration with a minimum-support objective is exact when completed. Rows restricted to a basis of the blind subspace form a linear matroid, so cost-ordered greedy selects a minimum-cost basis if one exists; grouped or noisy sensors do not obey that guarantee. Subspace intersection dimension follows dim(A+B)=dim(A)+dim(B)-dim(A intersect B). Migration residual is exactly the specified commutative diagram; lost directions are its within-fiber kernel. Cayley-Hamilton on A implies that the first n blocks of P A^t determine all later blocks, and on diag(A,B) the first 2n blocks determine the difference sequence. Reconstruction is annihilator duality. Pauli commutation is the symplectic bilinear pairing; for an isotropic rank-r subspace with independently consistent stabilizer phases, the code dimension is p^(n-r). Deterministic experiment design is weighted set cover over hypothesis pairs: an experiment covers the pairs for which its predicted outputs differ. No novel underlying algorithm claimed.

## Benchmark
Original hash-verified pilot: 602 grouped assertions passed, 0.411 s before edits; 602 passed after hardening (0.464 s). Extended fixed seed 20261225: **1,109 labeled checks passed**, including 75 exact rank/nullspace comparisons with SymPy DomainMatrix over GF(p), 30 binary support-optimum comparisons to SciPy/HiGHS MILP, and 75 sensor subset replays. All-time dynamic differences compared against complete finite-state trajectory cycles; other modules checked against direct enumeration, algebraic identities and negative controls. The check counts overlap across fixtures and are not independent trials. Same-author development, no blind external validation.

| Paired operation | Cases | AAE median ms | Reference median ms |
|---|---:|---:|---:|
| rank (2 x 4) | 75 | 0.0120 | 0.0587 SymPy |
| minimum support (n=6,10,14, binary) | 30 | 0.3069 | 3.4915 HiGHS |
| sensor certificate (5 candidates, n=4) | 75 | 0.0469 | 0.3046 exhaustive replay |

Times are wall-clock, single run, include adapter construction, not a fair general performance ranking. Rank cases are tiny and the exhaustive sensor checker verifies more than the greedy planner computes. On a sparse n=28 binary fixture, nullity 24 exceeds the AAE 100,000-vector bound; AAE returns budget exceeded while HiGHS finds support 2. Use solver backends for larger systems. Mixed-integer optimization is floating-point; check returned integer candidate and objective against exact AAE on small cases. Vendor/general tool feature and runtime superiority NOT established. No comparison to nonlinear SAT/SMT, general model checkers, noisy control or industrial architecture tools.

## Integrated synthetic configuration example
Three flag pairs obey parity invariants; existing telemetry reads one flag. No real production configuration or personal data. The CLI identifies an invisible support-two change, selects candidate indices 2 and 1 (zero-based) at total cost 5, reduces blind dimension from two to zero, and detects a lossy but invariant-preserving migration dropping the last pair. Full output is in example-result.json. All outputs are checkable using independent established tools. The advantage demonstrated is a coherent shared audit workflow, not an operation unavailable elsewhere. The CLI accepts a specification only; it cannot deploy or modify infrastructure.

## Decisions
- ACCEPTED: small exact linear auditing is useful; integrate into Sovrance engineering as an optional modeling/audit front end.
- REJECTED: arbitrary software, physical or quantum semantics follow from linear finite fields; speed dominance; integrated workflow proves novel computational capabilities.
- OPEN: independently acquired representative architecture fixtures; scalable MIP/SAT/SMT adapters, grouped/noisy sensors; signed certificates and external review; compare workflow effort and correctness against real alternative stacks under locked tasks.
- Fundamental physics: [CP-122 recurrence/geometry identifiability](../../docs/frontier-notes/CP-122-recurrence-geometry.md) gives a negative conditional result, not evidence of a substrate.

## Prior art / adoption
Targeted review of official [SymPy domain docs](https://docs.sympy.org/latest/modules/polys/domainsintro.html), [SciPy milp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html), [Koetter–Kschischang](https://arxiv.org/abs/cs/0703061), [Gottesman](https://arxiv.org/abs/quant-ph/9705052), classical rank-nullity/matroid greedy/Kalman observability and set cover; source abstracts/documentation, not full theorem audits or novelty clearance. SymPy and SciPy installed packages are invoked as independent reference implementations; no third-party code vendored. No physical measurements or target data accessed. Earlier five common-spectral constructions remain source references, not integrated computational adapters; this work does not claim to implement them.
