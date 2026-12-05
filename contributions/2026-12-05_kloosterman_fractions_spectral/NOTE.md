# Cycle #558 — Sums of Kloosterman Fractions and Applications

- **arXiv:** [`2611.34917`](https://arxiv.org/abs/2611.34917) ([math.NT])
- **Author:** Alexandru Pascadi
- **Domain:** Analytic Number Theory / Kloosterman Fractions / Automorphic Forms / Kuznetsov Trace Formula
- **Slug:** `kloosterman_fractions_spectral`

## Paper Summary & Verification Audit Findings

Pascadi improves the Bettin–Chandee trilinear bound for smooth/arbitrary bilinear & trilinear sums of Kloosterman fractions $\sum_{(m,n)=1} \sum_a \alpha_m \beta_n \nu_a e(\vartheta a \bar{m}/n)$ by combining an amplified Cauchy–Schwarz & complementary-divisor reciprocity reduction (`Prop. 3.1`–`3.6`), Weil's Kloosterman bound (`Thm. 3.8`, `Cor. 3.9`), and an adapted exceptional-spectrum Kuznetsov large sieve (`Thm. 4.1`, `Prop. 4.3`, `Thm. 4.4`, `Cor. 4.6`–`4.7`) with Kim–Sarnak exponent $\theta = 7/64$:

1. **Bézout Moduli Swapping & Complementary Divisor Phase Reduction (`Lem. 2.1`, `Prop. 3.2`, `Prop. 3.5`–`3.6`, `Prop. 4.3`):**
   - Verified `Lem. 2.1` ($\frac{\overline{ax} y}{b} + \frac{\overline{bx} y}{a} \equiv \frac{\bar{x} y}{ab} \pmod 1$) across coprime pairs, and every intermediate modular transformation step in `eq. (argument-manipulation)` (passing from $a_1 \bar{m}/(g u_1) - a_2 \bar{m}/(g g_2 u_2)$ via $dm = u_1\ell_1 - g_2 u_2\ell_2$ to the separated $u_2\ell_2$ and $g g_2$ phases with exact remainder $-da_1/(g g_2 u_1 u_2 \ell_2)$).
   - Verified the `Prop. 4.3` level-coupling congruence reconstruction: $t \equiv P g_0 z \bar{s} \pmod{P b g_0}$ recovers $t \equiv g_0 g_2 \ell_1' \ell_2 \pmod{d_0 |\delta|}$ and $t \equiv g_0 g_2 \ell_1 \ell_2' \pmod{d_0 |\delta'|}$.
2. **Spectral Exponent Optimization & Unconditional Kim–Sarnak Algebra (`Thm. 4.4`, `Cor. 4.7`):**
   - Verified all four optimizer pairs $(K, b)$ in `Thm. 4.4` maintain $b \ge 1 - 7\theta = 15/64 > 0$ at $\theta = 7/64$, monotonicity in $GD$ ($1 - 3/8 - 3\theta = 19/64 > 0$), and exact balanced trilinear exponents $(25/286, 79/286)$ and $(3/28, 79/700)$ in `Cor. 4.7`.
3. **Exact Application Exponent Verification (`Thm. 5.1`, `Thm. 5.2`, `Cor. 1.2`, `Thm. 5.3`):**
   - **Twisted Second Moment of $\zeta$ (`Thm. 5.1`):** Length bound $Y \le T^{207/389}$ matches $\frac{8 - 14\theta}{15 - 26\theta}\big|_{\theta=7/64} = 207/389$, beating $14/27$ and $17/33$ (approaching the Selberg limit $8/15$). Confirmed exact dominance $3/700 > 1/286$ proving $T^{79/700}Y^{1167/700} \le T^{79/286}Y^{389/286}$ throughout $Y^{389} \le T^{207}$.
   - **Convolutions in APs (`Thm. 5.2`, `Cor. 1.2`):** Verified all exponent derivations at $L = N^2 H$, the $N = X^{1/53}$ crossover, the threshold inequality $X^7/(N^{20}Q^{13}) \gg (X/N^{53})^{32/389} \ge 1$, and exact shift thresholds $|a| \le x^{175/389}$ ($x^{175/389} N^{2006/389}$ and $x^{339/389} N^{316/389}$).
   - **Determinant Equation (`Thm. 5.3`, `Cor. 1.3`):** Verified error bound $N^{11/12}$ for $|\Delta| \ll N^{4/3}$ ($7/8 + (1/32)(4/3) = 11/12 < 19/20$).

## Verification Artifacts

- [`KloostermanFractionsSpectral.lean`](KloostermanFractionsSpectral.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) formalizing the complementary-divisor integer cancellation law, Kim–Sarnak $\theta = 7/64$ derivations of $207/389$, $(25/286, 79/286)$, and $(3/28, 79/700)$, dispersion crossover/expansion exponents ($1/53$, $32/389$, $468/389$, $175/389$, $11/12 < 19/20$), monotonicity bounds, and concrete modular Bézout / reciprocity / level-congruence checks.
- [`verify_kloosterman_fractions_spectral.py`](verify_kloosterman_fractions_spectral.py): Pure-stdlib exact `Fraction` + integer modular-arithmetic verifier (`python3 -W error`, zero floats) testing `Lem. 2.1`, all 6 steps of `eq. (argument-manipulation)` over coprime parameter families, `Prop. 4.3` CRT level reductions, spectral parameter optimizations (`Thm. 3.8`, `Cor. 3.9`, `Thm. 4.4`, `Cor. 4.6`, `Cor. 4.7`), and all exponent identities in `Sec. 5`.
