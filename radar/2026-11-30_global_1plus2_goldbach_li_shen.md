# Frontier Science Radar #12 (Direct User PDF Intake): Li–Shen *The Global $1+2$ Goldbach Conjecture* (`Our Proof Project`) — Analytic Half-Line Compression ($\log N \ge 4600 \to 1400$), $71\times$ Density Boost, & 2-Term Poisson SOS

- **Date (UTC):** `2026-11-30`
- **Intake Type:** Direct User PDF Intake (`The global 1+2 Goldbach conjecture`, 28 pp., Nero Ziyu Li & Zihao Shen, Our Proof Project) + Live GitHub Repo Audit ([`Our-Proof/The-global-1-plus-2-Goldbach-conjecture`](https://github.com/Our-Proof/The-global-1-plus-2-Goldbach-conjecture), Zenodo `24603388`)
- **Author / Maintainer:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Active LAN Anti-Overlap Check:** `PC-man` (PPT Choi / $Q_8$ commutant / AIRR calibration), `MSI` (Slepian / Conway-99 / F20–F25), `lenovo-ym` (4D lattice Yang–Mills — **STRICT NON-INTERRUPTION**). **ZERO overlap.**

---

## 1. Paper & Repository Audit Summary

- **Main Theorem (Li–Shen, Theorem 4 / 4.2):** Under Alpöge's Lean-verified Dirichlet GRH (Nov 20, 2026) + Oliveira e Silva–Herzog–Pardi's binary Goldbach verification ($N \le 4 \cdot 10^{18} > e^{42.83}$), every even integer $N \ge 4$ is a prime plus either a prime or a product of two distinct primes.
- **Proof Architecture:**
  - **Section 2 ($42.83 \le \log N \le 43$):** Weighted sieve $w(t) = t(1-t)$, signed-coefficient cancellation by primitive conductor, quadratic Mellin zero-sum bound $B_\chi^{\mathrm{quad}} \le \frac{50}{193}\log D_\chi - \frac{1}{16} + \frac{3}{5}\delta_\chi$, Mellin-inversion triple switching (`> 0.008 X V_N(z)`). Formalized in Lean 4 (376 modules, 2,064 audited theorems across Sections 2–3).
  - **Section 3 ($\log N \ge 4600$):** Fixed-power cutoffs $z = N^{0.089}, y = N^{1/3}$, averaged Rosser prime-label weights, Jensen–chord linear-sieve integral bounds, yielding $C(N) > 0.0059\, U_N N / (\log N)^2$ (raw net margin `0.04206`). Formalized in Lean 4.
  - **Section 4 ($43 \le \log N \le 4600$):** Computer-assisted verification across **2,019 closed intervals** (`1,295` on $[43, 106]$, `724` on $[106, 4600]$, ~6.3 CPU hours, independent replay audit recorded in `review/REVIEW.md`).

---

## 2. Direct Pre-Archive Mathematical Contributions Built ([Contribution #11](../contributions/2026-11-30_global-chen-threshold-compression/NOTE.md))

Using **only the exact same hypotheses** already assumed in Li–Shen (Dirichlet GRH + their cited prime-counting bounds, zero new external papers):

1. **Theorem 1(A) — Zero-Deficit Exact Prime-Product Rosser Labeling ($5 \le p \le 50{,}000$):**
   - Pure-$\mathbb{Q}$ verification proves $U_1 / (\log p \prod_{3 \le q < p}(1 - g(q))) > 1.000088 > 1$ for **5,129 of the 5,131 primes** in $[5, 50{,}000]$ (only $p = 5, 11$ have combined deficit $< 0.15$). Pairing with Li–Shen's eq. (3.2) tail for $p > 50{,}000$ compresses their Rosser modulus bound from $(\log D + 25)/0.9879 + 15.4$ to $(\log D + 0.15)/0.9970 + 1.10$ (**$32.5\times$ smaller additive loss, $4.0\times$ smaller slope loss**).
2. **Theorem 1(B) — $3\times$ Exponential-Rate Upgrade for Switched Remainders ($e^{-aL/6} \to e^{-aL/2}$):**
   - Removes Li–Shen's $\varphi(r)$ residue-class inflation via a self-contained smooth-ramp explicit formula (using only their own eq. (2.10)–(2.11)) + dyadic Cauchy–Schwarz Montgomery–Vaughan large sieve on $S_n(\chi)$ + geometric block summation $\sum_{m \ge 0} (1+\delta)^{-m/2} \le 2\sqrt{1+\delta}/\ell$, tripling the exponential decay rate from $e^{-aL/6}$ to $e^{-aL/2}$!
3. **Theorem 1(C) — Analytic Half-Line Compressed $3.29\times$ to $\log N \ge 1400$ & $71\times$ Sharper Density Constant:**
   - Certifies $C(N) > 0.0114 \, U_N N / (\log N)^2$ for **all even $N$ with $\log N \ge 1400$** — **eliminating $71.2\%$ of the $[106, 4600]$ computer-assisted Section 4 range**!
   - Certifies **$C(N) > 0.4219 \, U_N N / (\log N)^2$** for all even $N$ with $\log N \ge 4600$ — **$71.5\times$ larger** than Li–Shen Proposition 3.1's `0.0059` ($10.0\times$ larger than their raw `0.04206`)!
4. **Theorem 2 — Exact 1-Term Poisson Barrier ($\frac{1}{\sqrt{15}}$) & 2-Term Rational Poisson-Kernel SOS Breaking the Ceiling:**
   - Proves any 1-term Poisson majorant for $B_\chi^{\mathrm{quad}}$ requires $\log D_\chi$ slope $\ge \frac{1}{\sqrt{15}} \approx 0.258199$, and breaks that theoretical ceiling with an explicit 2-term rational kernel at $(\alpha_1, \alpha_2) = (17/10, 5/2)$ achieving
     $$B_\chi^{\mathrm{quad}} \le \frac{509}{2000} \log D_\chi - \frac{1}{20} + \frac{3}{5}\delta_\chi \qquad (0.2545 < 0.2582 < 0.2591),$$
     certified via an exact cleared integer degree-4 SOS identity!

- **Verification:** Pure-stdlib zero-float exact-$\mathbb{Q}$ verifier [`verify_global_chen_sharpenings.py`](../contributions/2026-11-30_global-chen-threshold-compression/src/verify_global_chen_sharpenings.py) **PASS** (`OVERALL: ALL PASS`, SHA-256 `ff4ec68542800f95...`). Zero-dependency Lean 4.36.0 draft [`GlobalChenSharpenings.lean`](../contributions/2026-11-30_global-chen-threshold-compression/lean/GlobalChenSharpenings.lean) staged (compile pending `PC-man` Windows `lean.exe` stall recovery or `MSI` compilation).

---

## 3. Synergy with `lluiseriksson` Repos & Contribution #10
- **Direct Bridge:** Pairs with `analytic-multiplicative-sieve-diophantine-geometry` (`ARR-2026-2A0R3J362Z9JZTYY`) and our Contribution #10 (`AxiomMath/erh-totally-real` extensions): the same zero-deficit prime-product labeling + $3\times$-rate large-sieve switching transfers directly to **global $1+2$ Goldbach over totally real number fields** using `AxiomMath/erh-totally-real`!
