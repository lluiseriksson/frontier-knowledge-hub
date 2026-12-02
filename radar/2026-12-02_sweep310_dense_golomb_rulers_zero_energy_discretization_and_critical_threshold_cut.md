# Sweep #310 — Dense Golomb Rulers (Sharp WT Constant 4*sqrt(2)/3): Exact Lemma 6.1 Deficit (<1/m, 2x Cut), Zero-Energy-Error O(1/m^2) Discretization (126.5x Gain) & 2.52x Critical-Threshold Cut (`arXiv:2612.00687`)

- **Date (UTC):** 2026-12-02T11:51:00Z
- **Original author(s):** Patrizio Cintioli ([arXiv:2612.00687](https://arxiv.org/abs/2612.00687))
- **Contribution:** `contributions/2026-12-02_dense-golomb-rulers-exact-symmetric-discretization-zero-energy-error-and-critical-threshold` (#290)
- **Verification:** Python `0/0/0` (`7efd928896cce9f5`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Closed Form & $2\times$ Sharpening of Lemma 6.1:** proves $\varepsilon_m = \frac{4}{3} - B_m = \frac{1}{m} - \frac{5}{3m^2} + \frac{H_m}{m^3} < \frac{1}{m}$ for all $m \ge 1$ (2x sharper than Cintioli's $2/m$), proved for all $m$ in Lean 4.
  - **Zero-Energy-Error Moment-Matched Symmetric Discretization ($O(1/m) \to O(1/m^2)$):** exact rational nodes $a_j^* = \frac{3(j^4-(j-1)^4)}{4m(j^3-(j-1)^3)} \in ((j-1)/m, j/m)$ achieve $B_m^* = \frac{4}{3}$ with **zero energy error ($\varepsilon_m^* = 0$)** for every $m \ge 1$ and cut $\|K_m^* - K_0\|_\infty$ by **`14.9x` ($m=8$), `30.7x` ($m=16$), `62.6x` ($m=32$), `126.5x` ($m=64$)**.
  - **$2.00\times$–$2.52\times$ Compression of Theorem 1.4's Critical Threshold:** pure-$\mathbb{Q}$ and zero-axiom Lean 4 `decide` certify Theorem 1.4's $\frac{4n}{9\gamma}-1$ margin for all $n \ge 802$ (`2.00x` below `1600`) and critical exclusion ($\gamma=1$) for all $n \ge 636$ (`2.52x` below `1600`).
