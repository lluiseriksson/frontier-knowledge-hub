# Sweep #574 — p-adic Fourier Theory & Differentiable Functions: Constructive Lean 4 Universal Mahler-Newton Reconstruction, p-adic Character Coefficients & Berger Regularity Margin (`arXiv:2612.01709`)

- **Date (UTC):** 2026-12-03T02:44:32Z
- **Original author(s):** Laurent Berger ([arXiv:2612.01709](https://arxiv.org/abs/2612.01709))
- **Contribution:** `contributions/2026-12-03_padic-fourier-mahler-newton-reconstruction-and-berger-margin-lean` (#558)
- **Verification:** Python `0/0/0` (`23766b26f35133ae`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Mahler–Newton Reconstruction & `p`-adic Characters (Lean 4 `3/3`, `0 Classical.choice`):** proves `∑_{k=0}^n C(n,k) Δ^k f(0) = f(n)` for all `f, n`, `Δ^k((1+p)^n) = p^k(1+p)^n`, and `r - d + 1 = r <-> d = 1`.
  - **228-Check `p`-adic Mahler & Regularity Audit (`0/0/0`):** verifies 80 Mahler reconstructions, 48 character coefficients, and 100 `(d, r)` checks.
