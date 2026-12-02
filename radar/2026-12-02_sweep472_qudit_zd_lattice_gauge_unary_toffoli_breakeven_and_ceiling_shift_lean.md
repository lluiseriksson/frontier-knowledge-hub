# Sweep #472 — Qudit (2+1)D Z_d Lattice Gauge Theory Simulation: Unary-Iteration Toffoli Proof, Break-Even Equivalence & Analytical < 1/L Ceiling-Shift Bound in Lean 4 (`arXiv:2612.02264`)

- **Date (UTC):** 2026-12-02T22:32:01Z
- **Original author(s):** Samuel Godwood, Doğa Murat Kürkçüoğlu, Gabriel N. Perdue & Alessandro Roggero ([arXiv:2612.02264](https://arxiv.org/abs/2612.02264))
- **Contribution:** `contributions/2026-12-02_qudit-zd-lattice-gauge-unary-toffoli-breakeven-and-ceiling-shift-lean` (#455)
- **Verification:** Python `0/0/0` (`bf4593ecd53ab380`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Unary-Iteration Proof, Break-Even Equivalence & Analytical `< 1/L <= 0.05` Ceiling-Shift Theorem (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves `1+2+...+2^{b-1} = 2^b - 1` (`eq:unary-internal-nodes`), cleared-denominator break-even equivalence (`eq:prefactor-break-even`), and the exact analytical bound `0 <= a_cont - a_ceil < 1/L <= 0.05` for all `L >= 20`, plus a zero-axiom cert.
  - **40-Regime Exact `Fraction` Resource & `Z_d` Encoding Audit (`0/0/0`):** verifies `b = 1..20`, confirms `0 <= a_cont - a_ceil < 1/20` across `40` regimes (`max shift = 1/2000`), and verifies `Z_d` (`d = 3, 5, 7, 11`) encoding ratios.
