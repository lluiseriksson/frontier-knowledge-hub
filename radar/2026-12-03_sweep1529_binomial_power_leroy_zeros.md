# Sweep #1529 — Real-Rootedness of Binomial-Power Polynomials & the Le Roy Function (`arXiv:2611.40129`)

- **Date (UTC):** 2026-12-03T20:57:50Z
- **Contribution:** `#1483` (`contributions/2026-12-03_binomial_power_leroy_zeros/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1552` / `LEM-2026-12-03-333315599`
- **Paper:** Zakhar Kabluchko & Alexander Marynych, *Real-rootedness of $\sum_{k=0}^n \binom{n}{k}^\gamma z^k$ and $\sum_{k=0}^\infty \frac{z^k}{(k!)^\gamma}$* (`arXiv:2611.40129`, `math.CV`/`math.CA`/`math.CO`).
- **Verification:** Pure-stdlib zero-float exact Sturm-sequence Python (`115 ms`, `OVERALL: ALL PASS`, SHA-256 `b1e3426eeafff163d0d2d9330c6f059e9679d0ea243503db53ad9f37427bff3a`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `6` axiom-free `[]`).
- **Key Contributions:**
  1. **NEW Exact Maximal Extension of `Lemma 2.1` ($[1, 2] \to [1, 3]$) & Sharpness (`T1`–`T5`):** Proved $\int_0^r v D^s v\,\frac{dx}{x} \le 0$ holds for ALL $s \in [1, 3]$ via $E_s(v) = -\langle Dv, D^{s-2}(Dv)\rangle_r$ and the $K_\alpha$ identity (with exact endpoint law $E_3(v) = -\frac{1}{2}r^2(v'(r))^2 \le 0$), immediately extending `Prop. 3.1` to $s \in [1, 3]$ and `Prop. 6.4` Case 1 to $\gamma \in [2, 4]$; proved exact sharpness outside $[1, 3]$ via $v_1(x) = x(1-x)$ ($E_0 = +1/12$) and $v_2(x) = x(1-x)^2$ ($E_4 = +11/30$).
  2. **Zero-Float Exact Sturm & Cauchy-Index Verification:** Proved simple real-rootedness and strict interlacing for `32` $P_{n,\gamma}$ and `32` $Q_{n,s}$ polynomials (`28+28` interlacing pairs), plus `24` subcritical `Prop. 7.3` polynomials ($s < 0$).
  3. **Complete Algebraic, Total-Positivity & Section 8 Audit (`T6`–`T20`):** Verified `Eqs. (3.2), (3.4), (4.1), (5.1), (5.2)`, Brenke GF, `4,430` nonnegative `Cor. 1.5` Toeplitz minors, Fuss–Catalan `Eq. (8.5)` functional equation, and `Thm. 8.3` convolution/Chebyshev identities.
