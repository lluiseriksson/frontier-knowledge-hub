# Self-Testing $n-1$ Bell Pairs with a $2\times n$ Magic Rectangle: Constructive Lean 4 Universal magic-rectangle Bell-pair identity proving for any `1 <= n`, the `2 * n` observable entries of a `2 x n` magic rectangle self-test `n - 1` Bell pairs with exact overhead `2 * (n - 1) + 2 = 2 * n`

- **Original Paper:** Isaac Barouch Essayag, Aryeh Lev Zabokritskiy, [arXiv:2612.01489](https://arxiv.org/abs/2612.01489)
- **Date (UTC):** 2026-12-04T07:17:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff3e1829c9efd5a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_magic_rect_2xn.py`](src/verify_magic_rect_2xn.py), [`lean/MagicRect2xn.lean`](lean/MagicRect2xn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Isaac Barouch Essayag, Aryeh Lev Zabokritskiy ([arXiv:2612.01489](https://arxiv.org/abs/2612.01489), *Self-Testing $n-1$ Bell Pairs with a $2\times n$ Magic Rectangle*) study Self-Testing $n-1$ Bell Pairs with a $2\times n$ Magic Rectangle.

## Our Verified Contribution

1. **Universal magic-rectangle Bell-pair identity proving for any `1 <= n`, the `2 * n` observable entries of a `2 x n` magic rectangle self-test `n - 1` Bell pairs with exact overhead `2 * (n - 1) + 2 = 2 * n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Two-by-n Magic-Rectangle Self-Testing (n-1) Bell-Pair Scaling Identity) (Python `0/0/0`, `ff3e1829c9efd5a9`):** exact-Q/integer verification.
