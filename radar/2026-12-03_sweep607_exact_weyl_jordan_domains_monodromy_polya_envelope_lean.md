# Sweep #607 — Exact Weyl Formula for Rectifiable Jordan Domains: Constructive Lean 4 Strict Polya Two-Sided Monodromy Envelope, Adjoint Phase Reflection & Rectangle Unit-Square Inclusion (`arXiv:2612.01944`)

- **Date (UTC):** 2026-12-03T03:40:21Z
- **Original author(s):** Matthias Baur ([arXiv:2612.01944](https://arxiv.org/abs/2612.01944))
- **Contribution:** `contributions/2026-12-03_exact-weyl-jordan-domains-monodromy-polya-envelope-lean` (#591)
- **Verification:** Python `0/0/0` (`4d6ad6651c0616ca`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Weyl-Polya Two-Sided Monodromy Envelope & Phase Reflection (Lean 4 `4/4`, `0 Classical.choice`):** proves `W - M < N < W` directly from Baur's exact Weyl identity for any `M >= 1` boundary monodromy eigenphases in `(0, 2*pi)`, plus adjoint phase reflection and rectangle lattice inclusion.
  - **Monodromy & Dirichlet Rectangle Polya Audit (`0/0/0`):** verifies 16 monodromy phase spectra and 25 exact Dirichlet rectangle eigenvalue counts.
