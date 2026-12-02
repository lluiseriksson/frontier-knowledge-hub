# Sweep #366 — IQP-Based Quantum Processor Verification: Exact 2w-Fold Gray-Code + Spin-Flip Verifier Speedup (Theta(n^3) -> Theta(n^3/log n), 10.97x at n=128) & Minimal 4-Gate Interference-Cycle Theorem (`arXiv:2612.02387`)

- **Date (UTC):** 2026-12-02T17:16:26Z
- **Original author(s):** Petr Ptáček, Nur Keleşoğlu & Ryszard Kukulski ([arXiv:2612.02387](https://arxiv.org/abs/2612.02387))
- **Contribution:** `contributions/2026-12-02_iqp-quantum-processor-verification-gray-spin-flip-speedup-and-4gate-cycles` (#348)
- **Verification:** Python `0/0/0` (`439863dfc880d157`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact `2w`-Fold Per-Subset Verifier Speedup (`Theta(n^3) -> Theta(n^3 / log n)`):** exploiting global spin-flip symmetry `cos(-u) = cos(u)` (`2^w -> 2^{w-1}`) + single-bit Gray-code updates cuts total verifier op count by `Theta(log n)`, certified at `82006/7471 = 10.976x` (`> 9x` in Lean kernel) at `n = 128, m = 7`.
  - **Exact Minimal 4-Gate Interference-Cycle Theorem (`eq:adv-cycles`):** proves constructively that `|F|` is even, `w = 1` admits zero nonempty cycles (exactness of S1), `|F| >= 4` for all `w >= 2`, and the exact count of minimal 4-gate cycles is `binom(w, 2) * binom(n - w + 1, 2)`.
  - **Exact Finite-`w` Permutation-Symmetric Variance Identity & Even/Odd `M_s = 0` Parity Dichotomy:** formalizes Appendix `app`'s exact identity `sum (E[s_j s_k])^2 = w + (mu_2 - w)^2 / (w*(w-1))` and proves `M_s = 0` occurs iff `w` is even.
