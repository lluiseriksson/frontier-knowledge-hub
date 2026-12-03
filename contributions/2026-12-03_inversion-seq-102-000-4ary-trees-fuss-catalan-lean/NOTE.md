# (102, 000)-Avoiding Inversion Sequences & Full 4-Ary Trees: Constructive Lean 4 Structural 4-Ary Tree Leaf Law, Zero-Axiom [] 3-Fuss-Catalan Kernel & Sharp Length Ceiling 2m - 1

- **Original Paper:** Soon-Yi Kang, Sangwook Kim, Seonkyung Kim & Seunghyun Seo, [arXiv:2612.03228](https://arxiv.org/abs/2612.03228)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5339f996e3cb2e2f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_inversion_seq_102_000_4ary.py`](src/verify_inversion_seq_102_000_4ary.py), [`lean/InversionSeq102000FourAry.lean`](lean/InversionSeq102000FourAry.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Soon-Yi Kang, Sangwook Kim, Seonkyung Kim, and Seunghyun Seo ([arXiv:2612.03228](https://arxiv.org/abs/2612.03228), *`(102, 000)`-avoiding inversion sequences: Bijections with `4`-ary trees and refined enumeration*) prove that `(102, 000)`-avoiding inversion sequences with `m` distinct elements whose maximum occurs once are counted by the 3-Fuss-Catalan numbers `F_3(m) = C(4m, m)/(3m + 1)` via a recursive bijection with full 4-ary trees, and extend this to ordered forests of full 4-ary trees.

## Our Verified Contribution

1. **Structural 4-Ary Tree Leaf Law, Zero-Axiom `[]` 3-Fuss-Catalan Kernel & Sharp `2m - 1` Length Ceiling (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal structural induction on the inductive type `Tree4` of full 4-ary trees certifying `leaves(T) = 3 * internalNodes(T) + 1` and `totalNodes(T) = 4 * internalNodes(T) + 1` for EVERY full 4-ary tree `T`; (b) **ZERO-AXIOM `[]`** exact kernel evaluation of the 4-fold convolution recursion `F_3(0..5) = [1, 1, 4, 22, 140, 969]`; and (c) exact sharp length window `m <= len <= 2*m - 1` for every `000`-avoiding unique-max sequence with `m >= 1` distinct values.
2. **Exhaustive Brute-Force `(102, 000)` Enumeration (`n = 1..9`) & 4-Ary Forest Convolution Audit (Python `0/0/0`):** Exhaustively generates ALL `(102, 000)`-avoiding inversion sequences through length `9` (capturing all `m = 1..5` unique-max sequences completely!), certifying exact equality with `[1, 4, 22, 140, 969] = [F_3(1..5)]`, plus `35` ordered `k`-forest convolution identities.
