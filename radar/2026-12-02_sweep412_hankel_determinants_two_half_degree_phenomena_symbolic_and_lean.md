# Sweep #412 — Two Half-Degree Phenomena in Hankel Determinants: Constructive Lean 4 Proofs of q-Binomial Half-Degree & Binomial Invariance + Exact Q[x] 5x5 Symbolic Audits (`arXiv:2612.01583`)

- **Date (UTC):** 2026-12-02T19:50:51Z
- **Original author(s):** Kehan Chen, Lin Jiu & Wangwei Zhao ([arXiv:2612.01583](https://arxiv.org/abs/2612.01583))
- **Contribution:** `contributions/2026-12-02_hankel-determinants-two-half-degree-phenomena-symbolic-and-lean` (#395)
- **Verification:** Python `0/0/0` (`d71c1a1932bb0b6a`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves the exact universal `q`-binomial half-degree identity `H_1(a_k(x;q)) = (a_0 a_2 - a_1^2) + (q-1) a_0 a_1 x` (degree `2 -> 1`, and `-> 0` at `q=1`!), `3x3` unitriangular row-operation invariance, and zero-axiom shifted-Bernoulli half-degree certificate (`36*(B_1 B_3 - B_2^2) = -3x^2 + 3x - 1`).
  - **Exact `Q[x]` Symbolic Determinant Audit Through `5x5`:** verifies exact degree-`0` binomial-transform invariance on Catalan, Bell, generic, and Bernoulli sequences, shifted-Bernoulli degrees `2, 3, 4` with reflection symmetry, and `q = 2` exact half-degrees `1, 3, 6` vs naive `2, 6, 12`.
