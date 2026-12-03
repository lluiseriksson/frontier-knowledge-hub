# Sweep #604 — Classification of Spherical Nilcones: Constructive Lean 4 Exact Borel-Dimension Non-Sphericity Barriers for Classical Adjoint Nilcones (A_n, B_n, C_n, D_n) & Sym^3(C^{n+1}) (`arXiv:2612.01908`)

- **Date (UTC):** 2026-12-03T03:40:20Z
- **Original author(s):** Eric Yen-Yo Chen ([arXiv:2612.01908](https://arxiv.org/abs/2612.01908))
- **Contribution:** `contributions/2026-12-03_spherical-nilcones-classical-borel-dimension-barriers-lean` (#588)
- **Verification:** Python `0/0/0` (`5627febe41522c08`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Classical Spherical Nilcone Borel-Dimension Barriers (Lean 4 `4/4`, `0 Classical.choice`):** proves adjoint nilcone Borel bound holds iff `n <= 2` (Type `A`), `n = 1` (Type `B/C`), never for `n >= 3` (Type `D`), and `Sym^3` nilcone holds iff `n = 1`.
  - **Classical Types `A_n..D_n` & `Sym^2/Lambda^2/Sym^3` Audit (`0/0/0`):** verifies exact Borel & nilcone dimensions across `n = 1..24`.
