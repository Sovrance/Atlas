# MPR v0.5 — Weil graph-norm bounds and relational observation fibers
Date 2026-12-12. Additive work on main. No CSO, Groundstate, physical matrix or B13-CDL taint modification. Mathematical bounds and exact finite fixtures; no physical bridge claim.

## 1. Weil complement: analytic bound, impractical worst-case constants
Source: Connes–Consani–Moscovici, Zeta Spectral Triples, arXiv:2511.22755v1, §§3.1–3.2, especially (3.19)–(3.20). Work in log coordinates I=[-L/2,L/2], L=log x, x=lambda^2. Extend f by zero to R; Fourier convention hat f(t)=integral f(s)exp(-its)ds and Plancherel measure dt/(2pi). The closed semibounded form has archimedean symbol m(t)=Re psi(1/4+it/2)-log pi and bounded pole/prime terms B. Write a=1/4, b=t/2. The digamma series yields
m(t)=m(0)+sum_(j>=0) b^2/[(j+a)((j+a)^2+b^2)].
The summand is nonnegative and decreasing in j. Its integral on [0,infinity) is (1/2)log(1+b^2/a^2). The sum is bounded below by that integral and above by the integral plus 1/a. Since m(0)=-gamma-pi/2-3log2-log pi is between -6 and 0 (gamma<1, pi/2<1.6, log2<0.7, log pi<1.2), we obtain
-6+(1/2)log(1+4t^2) <= m(t) <= 4+(1/2)log(1+4t^2).
In particular |m(t)| <= 8+log |t| for |t|>=1, since sqrt(1+4t^2)<=sqrt(5)|t|. These bounds do not depend on RH.

The two pole rank-one terms (or the cross-term representation in (3.19)) have combined norm <=2 sqrt(x); each exponential e^(+-s/2) has squared norm sqrt(x)-1/sqrt(x). A compressed shift has norm <=1; therefore prime term n=p^k contributes <=2 log(p)/sqrt(n). Use ceil(sqrt(x)), floor(sqrt(n)), and integer upper bounds log2<1, log3,log5,log7<2, log11,log13<3. These follow from positive exponential series (e^2>7, e^3>13). This yields B bounds 10,58/3,76/3 at x=3,9,13. Including an endpoint shift n=x only overestimates. L<3 by e^3>13.

Let P_N project onto orthonormal periodic Fourier modes e_n=exp(2pi i n s/L)/sqrt L with |n|<=N, Q_N=I-P_N. For |t|<=T<=pi(N+1)/L and |n|>N, |hat e_n(t)|<=2/(sqrt L |2pi n/L-t|)<=2sqrt L/(pi |n|). For unit f in Q_N, Cauchy–Schwarz and sum_(n>N) n^-2<=1/N give |hat f(t)|^2<=8L/(pi^2 N). Thus low-band mass <=8LT/(pi^3 N). Set T=2^k, N=16T; pi>3 and L<3 give mass <1/16. Since log2>2/3 (atanh series at 1/3), m(t)>=-6+2(k+1)/3 for |t|>=T. The full complement form satisfies
Q_N A Q_N >= [-6+5(k+1)/8-||B||] Q_N
as a form inequality. This is not a finite-section eigenvalue estimate. The code evaluates rational bounds exactly. See weil_complement.mjs and weil-complement-result.json.

|N|x=3|x=9|x=13|
|--:|--:|--:|--:|
|256|-12.875|-22.2083|-28.2083|
|4096|-10.375|-19.7083|-25.7083|
|1048576|-5.375|-14.7083|-20.7083|
|268435456|-0.375|-9.7083|-15.7083|

The bounds grow but are far too loose to certify a practical ground-state separation. A positive complement bound alone does not certify the Schur correction, cross-block norm, or a full ground-state gap. Do not claim those. Need a sharper structured preconditioner exploiting signed shifts, exact archimedean matrix structure and local interval partitions; do not allocate these enormous cutoffs.

## 2. Mapped trial domain and explicit graph-norm tail
Use q=a4 q0-a0 q4 from v0.4, a_i=integral q_i. The coefficient grid is 10^-12 for each trial and 10^-24 for the combination. Code weil_trial_bounds.mjs converts Legendre polynomials to monomials via P_n(y)=2^-n sum_k (-1)^k binom(n,k)binom(2n-2k,n)y^(n-2k). Computes integral_(1/x)^1 q(y)^2 dy by exact integer summation with common rational denominator; no quadrature or cancellation rounding. The inverse E_x norm bound from v0.4 yields ||E_x q|| >= ||q||_(L2[1/x,1])/B_x, B_x=3,5,7. Subtract the v0.4 mapped absolute errors to give a positive norm lower bound on the mapped exact zero-integral combination.

|x|restricted trial norm lower|mapped trial norm lower|mapped exact norm lower|
|--:|--:|--:|--:|
|3|0.50723529|0.16907843|0.16903943|
|9|0.51667898|0.10333579|0.10327079|
|13|0.49436435|0.07062347|0.07053247|

This removes the nonzero-normalization gate at these scales. The values are rounded down by integer comparisons, not approximate square roots. A bound on the normalized candidate L2 error follows from ||u/||u||-v/||v|||| <=2||u-v||/min(||u||,||v||); it is still not a Weil residual.

For the mapped polynomial trial w(s)=E_x q(y), y=exp(s)/sqrt(x), s in I (equivalently y in [1/x,1]), extend by zero. Each summand sqrt(y)q(ny) restricted to y<=1/n has finite variation and possible endpoint jumps. Let M=sum |q_i| and J=sum |q_i| i(2i+1), in even Legendre coordinates, using |P_(2i)|<=1 and |P'_(2i)|<=i(2i+1). For each term total variation <=4M+J: integral of derivative of sqrt(y) contributes <=M, derivative of q contributes <=J, and two endpoint jumps <=2M. Hence V<=x(4M+J). Exact ceiling bounds V=1031,12746,29443. For t!=0, distributional integration by parts gives |hat w(t)|<=V/|t|. Together with the symbol bound this proves m hat w belongs to L2, including the finite low-frequency range. The compressed multiplier applied to w belongs to L2; the bounded terms preserve this, so w lies in the operator domain of the closed semibounded form realization. No periodic smoothness assumption or silently discarded boundary jumps.

Let M_T be the compressed multiplier with symbol m(t) 1_(|t|<=T), T>=1. Plancherel gives
|| (A-(M_T+B))w ||^2 <= V^2/(pi T) [(8+log T)^2+2(8+log T)+2].
Integrate (8+log t)^2/t^2 exactly by integration by parts. For T=2^k use log T<k and pi>3. The exact integer test selects k=51,58,61 respectively to make the norm error <1e-3. This is a rigorous truncation tail for the polynomial trial only, not a computed residual; these cutoffs are impractical. No numerical evaluation of M_T w or certified graph-norm closeness to the exact prolate combination has been performed. The unbounded-operator gate remains open.

## 3. MPR-05b/08: exact relational observation fibers
Files relational_fibers.mjs and relational-fibers-result.json. Use all 41 labeled simple graphs on four vertices with no isolated vertex; graph states |G>=1/4 sum_b (-1)^(sum_edges b_i b_j)|b>. Define H_G=I-|G><G| and rho_G=(I+15|G><G|)/31 at exp(-beta)=1/16. All global spectra and thermal traces coincide; all one-qubit marginals are I/2. All pair ZZ expectations vanish. Fixed qubit labels and Pauli axes are part of observation model. Distinct labels are not claims of inequivalence under arbitrary local Clifford or qubit permutations.

Compute all 255 nonidentity Pauli expectations directly by exact integer amplitude sums (real states give zero for odd Y count), with thermal expectation scaled by 15/31. Independently verify each graph generator X_i product_neighbors Z_j has expectation +1 in pure graph state. For a pair, purity from orthogonal Pauli expansion equals (961+225k)/(4*31^2), k the number of nonidentity supported stabilizer expectations of modulus 1. Pair purities are targets excluded as explicit observations, though they are deterministic transforms of full pair Pauli data and thus not independent validation.

|Observations|Fiber count|Unique labeled candidates|All pair purities determined|
|--|--:|--:|--:|
|Global thermal + single-qubit Pauli|1|0/41|0/41|
|+ pair ZZ|1|0/41|0/41|
|All Pauli weight <=2|41|41/41|41/41|
|All weight <=3|41|41/41|41/41|
|All weight <=4|41|41/41|41/41|

Construct deterministic greedy decision tree using expectation queries X_i times nonempty Z subsets on other qubits. Select query minimizing largest remaining child fiber, break ties in enumeration order. Every leaf singleton, worst path nine exact expectation queries. Not claimed optimal, not nine individual quantum measurements, not statistical or hardware confirmation. Finite-shot extensions require confidence intervals and noise/error model before any experimental inference. Scope limited to this declared family; arbitrary four-qubit states need not be identified by pair marginals.

The general finite-fiber principle is exact: for finite candidate universe C and observation map O, a target F is identifiable at observation o iff F is constant on O^-1(o); equivalence of objects may instead be tested by singleton quotient fibers. Adding observations refines partitions monotonically, and a deterministic function of existing observations adds no information. This supplies a small operational bridge to Atlas's forced/permitted/nonidentifiable semantics without altering the canonical verifier or PIR.

## 4. Next gate and limitations
Prioritize a structured complement estimate that can be computed at usable cutoff, finite-block interval bounds and cross-block residuals, then the true Weil ground-state isolation. Current results establish polynomial trial domain, norm, and Fourier-tail budget only. The exact prolate combination needs graph-norm error propagation, not just L2. Relational track should test adversarial states outside graph family, e.g. GHZ phase variants indistinguishable by every proper reduced density matrix, then finite-shot measurement design. All choices exploratory, no independent empirical bridge or physical claim. Executed core functions in JavaScript isolate, not standalone Node or complete Atlas regression. Preserve all historical certificates and ongoing CSO research.
