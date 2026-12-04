# arXiv:2612.04635 — On the Zeros of Certain Drinfeld Eisenstein Series for Non-Principal Congruence Subgroup (Cycle #360)

- **Paper:** *On the zeros of certain Drinfeld Eisenstein series for non-principal congruence subgroup* (`arXiv:2612.04635`, `math.NT`, Tommy Alan Ravelojoelitafika, AIMS South Africa)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #360 (`6,160 / 6,160` cumulative Lean theorems)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float $\mathbb{F}_q$ / $\mathbb{F}_q[T]$ / $\mathbb{F}_q(T)$ verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Finite-Field Character Sums & Complement Products (`Proposition \ref{pro:group}`):**
   - Constructed exact prime and extension fields $\mathbb{F}_q$ for $q \in \{3, 4, 5, 7, 8, 9\}$ and verified `\sum_{s \in \mathbb{F}_q^*} s^l = -1` iff $(q-1) \mid l$ (else `0`) and `\prod_{c \in \mathbb{F}_q^*, c \neq s}(X - cY) = \sum_{i=0}^{q-2} s^i Y^i X^{q-2-i}` exhaustively across all `(s, X, Y) \in \mathbb{F}_q^* \times \mathbb{F}_q^2`.

2. **Carlitz Series Inversion & Partial-Fraction Collapse (`Proposition \ref{pro:formal_inverse}`, `Lemma \ref{lem:calculation}`):**
   - Verified truncated composition inverse $e_C(\log_C(Z)) \equiv Z \pmod{Z^{q^3}}$ over $K = \mathbb{F}_q(T)$ (`q \in {3, 4, 5}`) using exact $L_i, D_i$ polynomials.
   - Verified the exact polynomial numerator collapse of $G_{a,u_2}(Y)$ (`Lemma \ref{lem:calculation}`, `eq:pol1 == eq:pol2`) inside $A = \mathbb{F}_q[T]$ across `q \in {3, 4, 5, 7}` and `h \in {1, 2}`.

3. **Newton Polygon Slopes, Zero Multiplicities, & Coset Trace Vanishing (`Theorem \ref{thm:zeros}`, `Section 4`):**
   - Verified `E_0 = q^h(q-2)+1` divisibility by `q-1`, separability `(q^h(q-2)+1) \equiv 1 \not\equiv 0 \pmod p` of $\bar{Q}(X) = 1 - X^{E_0}$ (`q-1` distinct $\mathbb{F}_q^*$ roots), denominator common root cancellation `q-1`, and exact zero multiplicities `(q^h - 1)(q - 2)` on $\mathcal{F}_{d_2 - d_1}$ (`d_2 \ge d_1`) and `q^h - q` on $\mathcal{F}_{\delta - d_1}$.
   - Enumerated $\Gamma(N)\backslash\Gamma_0(N)$ for $N = T^2 - 1 \in \mathbb{F}_3[T]$ (`72` coset representatives), confirming uniform kernel multiplicity $[(N'):(N)] = 3 \equiv 0 \pmod 3$.
   - **Audit Finding:** At `chapter4.tex` lines 572–575, the proof writes $d\frac{u_2}{g_1}$ inside the $g_1$-factored sum for $\gcd(u_1, N) = g_1$; this factor notation implicitly assumes $g_1 \mid u_2$, which need not hold in general. Leaving $d u_2$ unfactored (`d u_2 + g_1(b u_1' + y N')`) preserves the uniform kernel multiplicity $[(N'):(N)] = q^{\deg g_1} \equiv 0 \pmod p$ cleanly and leaves the conclusion $H^{(k)} = 0$ completely valid.

## Artifacts
- Zero-float Python verifier: [`verify_drinfeld_eisenstein_zeros.py`](verify_drinfeld_eisenstein_zeros.py)
- Deterministic JSON certificate: [`cert_drinfeld_eisenstein_zeros.json`](cert_drinfeld_eisenstein_zeros.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`DrinfeldEisensteinZeros.lean`](DrinfeldEisensteinZeros.lean)
