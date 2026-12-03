# Extremal Graphs with a Given Number of Perfect Matchings (Hartke-Stolee-West-Yancey Conjecture): Constructive Lean 4 Exact Block-Glue Bijection, Strict Monotonicity of L & All-t K_{2t} Sharpness

- **Original Paper:** Fuliang Lu & Zixuan Yang, [arXiv:2612.03436](https://arxiv.org/abs/2612.03436)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2b145dd08f414f52`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_extremal_perfect_matchings.py`](src/verify_extremal_perfect_matchings.py), [`lean/ExtremalPerfectMatchings.lean`](lean/ExtremalPerfectMatchings.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fuliang Lu and Zixuan Yang ([arXiv:2612.03436](https://arxiv.org/abs/2612.03436), *On the structure and size of extremal graphs with a given number of perfect matchings*) prove the Hartke-Stolee-West-Yancey conjecture via Lovasz's Cathedral Theorem and the Kelmans transformation: for every matchable graph `G` with excess `c(G) = e(G) - n(G)^2/4 >= 0`, `Phi(G) >= L(c(G))` where `L(t(t-1) + k - 1) = k*(2t - 1)!!` (`1 <= k <= 2t`), and prove `lim_{p -> inf} m_p = inf`.

## Our Verified Contribution

1. **Seamless Hartke-Lu-Yang Block-Glue Bijection, Strict Monotonicity of `L` & Universal All-`t` `K_{2t}` Sharpness (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for EVERY `t >= 1`: (a) exact zero-gap, zero-overlap block glue `C(t + 1, 1) = C(t, 2t) + 1` and `(2t + 1) * (2t - 1)!! = (2(t + 1) - 1)!!`; (b) exact block-boundary step `L(t + 1, 1) = L(t, 2t) + (2t - 1)!! > L(t, 2t)` (certifying `L` is strictly increasing on all of `N`); and (c) universal sharpness `e(K_{2t}) - (2t)^2/4 = t*(t - 1) = C(t, 1)` certifying `K_{2t}` attains exact equality `Phi(K_{2t}) = L(c(K_{2t}))` for ALL `t >= 1`!
2. **Exact Bitmask Perfect-Matching & 110-Index Bijection Audit (Python `0/0/0`):** Verifies `C(t, k)` bijects onto `0..109` with strictly increasing `L`, exact `K_{2t}` sharpness (`t = 1..15`), and direct bitmask DP perfect-matching counts on `K_2..K_8` plus 16 split-bipartite graphs (including sharp equality `K_{3,3} + K_3` at `c = 3, Phi = 6 = L(3)`!).
