# Sweep #4697 — Explicit Threshold $E_7(14000)$ for $1+1.70$ in Goldbach & $1+1.9996$ for All Even $N \ge 4$ (`arXiv:2612.04463`, Cycle #323)

- **Date:** 2026-12-04
- **Authors & Paper:** Zihao Guo, Nero Ziyu Li, Zhengwang Luo, Zihao Shen & Ziang Yan, *An explicit threshold for $1+1.70$ in Goldbach's problem and a bound for all even integers*, `arXiv:2612.04463` (`math.NT`)
- **Contribution:** [#4595 — `contributions/2026-12-04_goldbach_170_explicit/NOTE.md`](../contributions/2026-12-04_goldbach_170_explicit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4721` | **Lemma ID:** `LEM-2026-12-04-333315683`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float `Fraction` verifier `OVERALL: ALL PASS` (`2 ms`, SHA-256 `04bf6771721bcd78009c7bd9cfe206779653da5a948b1678ac07013df10acefd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Eight-Band & Twelve-Band Rational Enclosures (`Section 2`, `T1`–`T10`):** Exact summation of all 13 directed table rows (`205974261198406510957 * 10^-20`), fifth-stage rational `(202907752939207/10^17 + 317417617943506443189/2^79)` bracket (`D_{1,2}/H_N > 2.05987786939020877659`), exact 23-term $\operatorname{arctanh}$ endpoint separation at `0.737365561` (`-2.76e-9`) vs `0.737365562` (`+6.408362163e-9`), and 12-band `.7077` margin `0.000371392018`.
2. **Signed Sieve $1+1.699998$ at $N \ge E_7(14000)$ (`Section 3`, `T11`–`T15`):** Verified 7th/8th-layer ordered savings (`873719630599/10^15`), upper-sieve ceiling `6.633776680679`, cutoff error `< 1/25000`, 41-digit exact certificate `37266458018213287132414810713903145151123 / 1575e37`, final `log(500000/349999)` margin in `(3439258e-12, 3439259e-12)`, and $C_{E_7(14000)} = \frac{4}{3} C_2$.
3. **All-Even $1+1.9996$ Check (`Section 4`, `T16`–`T20`):** Verified `100 = 79 + 3*7` ($3^{2500} < 7^{2499}$) and `1 - 0.998870632 = 0.001129368`.
