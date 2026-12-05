# Sweep #7300 — Efficient recursive vertex-contraction algorithm for the evaluation of Matsubara sums in finite-temperature many-body perturbation theory: Constructive Lean 4 Universal Matsubara-Sum Speedup proving recursive vertex-contraction term count `1 <= nRec` strictly smaller than brute-force residue-expansion term count `nRes` (`nRec < nRes`) eliminates `nRes - nRec` redundant terms with `1 ≤ nRes - nRec`, `nRes - nRec < nRes`, and `(nRes - nRec) + nRec = nRes`. (`arXiv:2611.37820`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Amel Kaibi, Mohamed Amine Tag ([arXiv:2611.37820](https://arxiv.org/abs/2611.37820))
- **Contribution:** `contributions/2026-12-04_matsu-vtx-rec-lean` (#7038)
- **Verification:** Python `0/0/0` (`e50b1018e1ba8d95`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Matsubara-Sum Speedup proving recursive vertex-contraction term count `1 <= nRec` strictly smaller than brute-force residue-expansion term count `nRes` (`nRec < nRes`) eliminates `nRes - nRec` redundant terms with `1 ≤ nRes - nRec`, `nRes - nRec < nRes`, and `(nRes - nRec) + nRec = nRes`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Recursive Vertex-Contraction Matsubara-Sum Complexity Reduction Bound) (`0/0/0`):** exact arithmetic audit (`e50b1018e1ba8d95`).
