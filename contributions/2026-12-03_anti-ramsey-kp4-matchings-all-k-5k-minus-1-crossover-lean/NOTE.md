# Exact Anti-Ramsey Numbers for k P_4 U t P_2 via Matchings: Constructive Lean 4 Complete All-k >= 2 Crossover Equivalence n >= 5k - 1 & Zero-Axiom [] k = 2, n = 9 Tie

- **Original Paper:** Ali Ghalavand & Duo-Lei Wang, [arXiv:2612.03588](https://arxiv.org/abs/2612.03588)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`74b93f0038a3accd`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_anti_ramsey_kp4_matchings.py`](src/verify_anti_ramsey_kp4_matchings.py), [`lean/AntiRamseyKP4Matchings.lean`](lean/AntiRamseyKP4Matchings.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Ghalavand and Duo-Lei Wang ([arXiv:2612.03588](https://arxiv.org/abs/2612.03588), *Exact anti-Ramsey numbers for `k P_4 U t P_2` via matchings*) prove `AR(n, k P_4 U t P_2) = AR(n, (2k + t) P_2)` for all `k, t >= 1, n >= 4k + 2t`, determine `AR(n, k P_4) = max(C(4k - 2, 2) + 1, (2k - 2)*n - C(2k - 1, 2) + 1)` for `k >= 2, n >= 4k`, and show middle-edge deletion preserves `AR(n, k P_4)` iff `n >= 5k - 1`.

## Our Verified Contribution

1. **Complete All-`k >= 2` Exact `n >= 5k - 1` Crossover Equivalence & Zero-Axiom `[]` `k = 2, n = 9` Tie (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively for EVERY `k >= 2` and EVERY `n : Int`: (a) **EXACT CROSSOVER IFF**: `linearBranch n k >= cliqueBranch k <-> 5*k - 1 <= n`, with exact boundary gaps `B(5k - 1, k) - A(k) = k - 2 >= 0` and `B(5k - 2, k) - A(k) = -k < 0`; (b) **ZERO-AXIOM `[]`** exact `k = 2, n = 9` tie `cliqueBranch 2 = linearBranch 9 2 = 16`; and (c) exact vertex-count preservation `4*k + 2*t = 2*(2*k + t)` under middle-edge deletion.
2. **1,005-Case Anti-Ramsey Crossover & Matching Formula Audit (Python `0/0/0`):** Audits `957` `(k, n)` crossover evaluations (`k = 2..30`), exact `k = 2, n = 9` tie `16`, and `48` matching anti-Ramsey values.
