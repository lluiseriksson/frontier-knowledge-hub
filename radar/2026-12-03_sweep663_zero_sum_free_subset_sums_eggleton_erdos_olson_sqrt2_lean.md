# Sweep #663 — Zero-Sum Free Subset Sums and Olson Constants (Eggleton-Erdos & Subocz): Constructive Lean 4 Olson sqrt(2|G|) Implication, Parity Closed Forms & Prefix Dominance (`arXiv:2612.03591`)

- **Date (UTC):** 2026-12-03T04:38:59Z
- **Original author(s):** Dongchun Han & Qinghai Zhong ([arXiv:2612.03591](https://arxiv.org/abs/2612.03591))
- **Contribution:** `contributions/2026-12-03_zero-sum-free-subset-sums-eggleton-erdos-olson-sqrt2-lean` (#647)
- **Verification:** Python `0/0/0` (`a58e12ebf84270c3`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Eggleton-Erdos-to-Olson `sqrt(2|G|)` Implication & Parity Closed Forms (Lean 4 `3/3`, `0 Classical.choice`):** proves `d^2 + 3 <= 2*|G|` from `|Sigma(A)| >= floor(d^2/2) + 1`, exact even/odd formulas, and strict prefix gap for `d >= 3`.
  - **Explicit Eggleton-Erdos Attaining Sets (`d = 2, 4, 5`) Audit (`0/0/0`):** verifies `{1,2} mod 4`, `{1,3,4,8} mod 10`, and `{1,2,7,8,9} mod 14` attain `floor(d^2/2) + 1` exactly.
