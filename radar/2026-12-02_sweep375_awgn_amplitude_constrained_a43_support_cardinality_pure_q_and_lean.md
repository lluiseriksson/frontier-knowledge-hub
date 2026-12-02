# Sweep #375 — Amplitude-Constrained AWGN A^{4/3} Support Cardinality Lower Bound: Pure-Q 6th-Power Certificate for C_* in (0.163027, 0.163029), KKT Comparison & Dual-Proof Unification (`arXiv:2612.01667`)

- **Date (UTC):** 2026-12-02T17:49:41Z
- **Original author(s):** I Made Tristan Hope Firdaus, Luca Barletta & Alex Dytso ([arXiv:2612.01667](https://arxiv.org/abs/2612.01667))
- **Contribution:** `contributions/2026-12-02_awgn-amplitude-constrained-a43-support-cardinality-pure-q-and-lean` (#357)
- **Verification:** Python `0/0/0` (`4aa8b4fdb7b6f2c5`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Pure-`Q` & Zero-Axiom Lean 4 Kernel Certification of Theorem 2's Constant:** certifies `b_0 in (1.4466, 1.4468)`, `beta_max in (0.4252, 0.4253)` (confirming Fig. 1's `beta = 0.4`), and `C_* = (1/4)*(c_1/(4*c_2))^(1/6) in (0.163027, 0.163029)` purely over `Q` via 6th-power inequalities!
  - **Constructive KKT Comparison (`lem:comparison_inequalities`), Shannon–McKellips Sandwich (`lem:capacity_bounds`) & Interior Weight Shift (Prop. 1):** all proved constructively in Lean 4.36.0 with zero `Classical.choice`.
  - **Dual-Proof Unification & Semicircle Riemann Sum (`lem:riemann_sum_lower_bound`):** certifies pure-`Q` lower/upper Riemann brackets converging to `pi/2` and exact equivalence of Toeplitz and deconvolution proofs (`1/3 + 1 = 4/3`, prefactor `sqrt(beta)/4`).
