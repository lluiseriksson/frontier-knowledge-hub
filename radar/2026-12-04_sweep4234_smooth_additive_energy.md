# Sweep #4234 — Constructive Lean 4 Audit, Errata Refutation & Tightened Bounds for Additive Energy of Smooth Numbers (`arXiv:2612.05935`)

- **Date:** 2026-12-04
- **Paper:** Adam J. Harper, Lilian Matthiesen & Igor E. Shparlinski, *Bounding the Additive Energy of Smooth Numbers*, `arXiv:2612.05935` (`math.NT`)
- **Contribution:** [#4135 — `contributions/2026-12-04_smooth_additive_energy/NOTE.md`](../contributions/2026-12-04_smooth_additive_energy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4257` | **Lemma ID:** `LEM-2026-12-04-333315660`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`77 ms`, SHA-256 `305c8883ec3ea641747ddc3ece00035468a2ff1d145bac92880e906cd8595bb2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Finding F1 — Section 3.3 Errata (`T12`, `T16`):**
   - **F1a (Line 992):** Stray out-of-scope factor `r` in `\lfloor \log x / \log y \rfloor r` breaks $y^\ell \le x$ (line 963) for every $r \ge 2$; removing `r` restores the bound.
   - **F1b (Lines 902 & 919):** Dropping $n_4 \in \mathcal{S}(x, y)$ and $\nu_p(n_4) \le k$ introduces $n_1 + n_2 = n_3$ zero-triples ($194$ already in $\mathcal{S}(60, 5)$) where $\nu_p(0) = \infty$; we prove line 936's $\nu_p(n_3) = \nu_p(n_1 + n_2)$ still survives since $n_1 + n_2 \ge 2$, while diagonal $n_2 = n_3$ vanishes in $V_1$.
2. **Finding F2 — Line 826 Hidden Constraint $\varepsilon \le 2\log(3/2)$ (`T9`):** Using exact zero-float alternating-series bounds $0.40546 < \log(3/2) < 0.40547$, proves line 826 fails for $\varepsilon = 5/6 \in (0, 1)$ while holding strictly for all $\varepsilon \le 4/5$ (including $\varepsilon = 1/3$ on line 833).
3. **Four Exact Constructive Tightenings (`T1`, `T5`–`T6`, `T8`, `T14`, `T17`):** Constant-free Cauchy–Schwarz $(2x - 1)E(x,y) \ge \Psi(x,y)^4$; Lemma 2.4 hockey-stick $\Psi_q(q,y) \ge \binom{|P|+k}{k}$; sharpened eq. (3.5) threshold $A \ge \frac{2(1-\varepsilon)}{c\varepsilon} + 1$; Jensen tightening $(a+b+c)^\ell \le 3^{\ell-1}(a^\ell+b^\ell+c^\ell)$ (saving $3\times$ over line 923); and universal $\sum_{r=1}^\ell r^\ell < 2\ell^\ell$ (lines 982–985).
4. **Universal Core & Exact Computations (`T2`–`T4`, `T7`, `T10`–`T11`, `T13`, `T15`, `T18`–`T20`):** Certified Lemma 2.3 ($1,576$ pairs on $\mathcal{S}(5000, 11)$, tight $\alpha \ge 1/2, k \ge 4$), $p$-adic ultrametric coprime lift ($9,405$ hits on $\mathcal{S}(60, 5)$), and exact smooth energies up to $x = 5000$ ($x = 40$ kernel-certified).
