# Sweep #711 — Optimal Single-Shot Discrimination Error Floor of a Relaxing Qubit: Constructive Lean 4 Reciprocal-SNR Closed-Form Ratio & Zero-Axiom [] Strict Monotonicity P_e*(1) < P_e*(1/2) < P_e*(1/3) < 1/2 (`arXiv:2612.03896`)

- **Date (UTC):** 2026-12-03T05:44:00Z
- **Original author(s):** Sinan Bugu ([arXiv:2612.03896](https://arxiv.org/abs/2612.03896))
- **Contribution:** `contributions/2026-12-03_relaxing-qubit-error-floor-reciprocal-snr-monotonicity-lean` (#693)
- **Verification:** Python `0/0/0` (`db760649640b85b2`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Reciprocal-SNR `m^m e^{-m}/m!` Collapse & Zero-Axiom `[]` Strict Ordering `P_e*(1) < P_e*(1/2) < P_e*(1/3) < 1/2` (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves all-`m` ratio identity and exact rational brackets.
  - **25-Step High-Precision Rational `e`-Bracket Audit (`0/0/0`):** verifies strict monotonicity across `Lambda = 1..1/25` and landmark floors `0.3160..0.3880`.
