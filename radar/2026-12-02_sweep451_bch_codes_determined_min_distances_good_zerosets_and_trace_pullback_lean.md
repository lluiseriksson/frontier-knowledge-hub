# Sweep #451 — Infinitely Many New Families of BCH Codes With Determined Minimum Distances: Constructive Lean 4 Proofs of Theorems 2.1, 2.2 & Lemma 2.1 + Finite-Field BCH Codeword Audit (`arXiv:2612.01079`)

- **Date (UTC):** 2026-12-02T21:49:27Z
- **Original author(s):** Ziyan Xie, Hao Chen, Xiwang Cao & Gaojun Luo ([arXiv:2612.01079](https://arxiv.org/abs/2612.01079))
- **Contribution:** `contributions/2026-12-02_bch-codes-determined-min-distances-good-zerosets-and-trace-pullback-lean` (#434)
- **Verification:** Python `0/0/0` (`d8a92602b67d8f06`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `3` `[propext]`-only)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`, `3` `[propext]`-only):** proves characteristic-`p` formal-derivative constancy `g'(x) = lam mod p` (**Theorem 1.1 / 2.1**), trace formal derivative `Tr'(x) = 1 mod p` for all `p | q` (**Theorem 1.2 / 2.2**), exact Lagrange–Vandermonde kernel identities (**Lemma 2.1**), and a kernel-checked `F_{16}` certificate verifying BOTH the weight-`4` codeword from `x^4+x+1` AND the weight-`8` trace-pullback codeword `Tr^{-1}(A)` (`7/7` parity checks).
  - **Explicit Finite-Field BCH & Rabin Irreducibility Audit:** constructs `F_4, F_{16}, F_{64}, F_{27}`, verifies explicit minimum-weight BCH codewords for Table 1/2 binary trinomials/pentanomials (`d = 2, 4, 6`), ternary `x^3+2x+1` (`d = 3`), and `Tr^{-1}(A)` (`d = 8`), plus `7` additional Table 1/2 polynomials up to degree `30` (`0/0/0`).
