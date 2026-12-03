# Zero-Sum Free Subset Sums and Olson Constants (Eggleton-Erdos & Subocz): Constructive Lean 4 Olson sqrt(2|G|) Implication, Parity Closed Forms & Prefix Dominance

- **Original Paper:** Dongchun Han & Qinghai Zhong, [arXiv:2612.03591](https://arxiv.org/abs/2612.03591)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a58e12ebf84270c3`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_zero_sum_free_olson.py`](src/verify_zero_sum_free_olson.py), [`lean/ZeroSumFreeOlson.lean`](lean/ZeroSumFreeOlson.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dongchun Han and Qinghai Zhong ([arXiv:2612.03591](https://arxiv.org/abs/2612.03591), *Zero-sum free subset sums and Olson constants*) resolve Eggleton and Erdos's extremal problem by proving that for large `d`, `min |Sigma(A)| = floor(d^2 / 2) + 1` over `d`-element zero-sum free subsets of finite abelian groups, deducing the `sqrt(2|G|)` zero-sum threshold, exact large cyclic Olson constants, and Subocz's conjecture.

## Our Verified Contribution

1. **Eggleton-Erdos-to-Olson `sqrt(2|G|)` Threshold, Even/Odd Closed Forms & Strict Prefix Separation (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact Han-Zhong Olson implication: `|Sigma(A)| >= floor(d^2/2) + 1` and zero-sum freeness (`|Sigma(A)| + 1 <= |G|`) force `d^2 + 3 <= 2*|G|` (strictly `d^2 < 2*|G|`, so every `d >= sqrt(2*|G|)` subset has a nonempty zero-sum!); (b) exact parity closed forms `floor((2m)^2/2) + 1 = 2m^2 + 1` and `floor((2m + 1)^2/2) + 1 = m^2 + (m + 1)^2`; and (c) exact dominance `floor(d^2/2) + 1 <= d*(d + 1)/2` for all `d >= 2` (strict for `d >= 3`).
2. **Exact Attaining Eggleton-Erdos Witnesses (`d = 2, 4, 5`) & Cyclic Prefix Audit (Python `0/0/0`):** Certifies explicit zero-sum free attaining sets `{1, 2}` in `Z/4Z` (`3`), `{1, 3, 4, 8}` in `Z/10Z` (`9`), and `{1, 2, 7, 8, 9}` in `Z/14Z` (`13`), plus `39` parity/Olson checks and `10` cyclic prefixes.
