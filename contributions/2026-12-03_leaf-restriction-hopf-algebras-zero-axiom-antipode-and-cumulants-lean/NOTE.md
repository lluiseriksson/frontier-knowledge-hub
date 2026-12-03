# Leaf-Restriction Hopf Algebras on Reduced Forests and Nested Cumulants: Zero-Axiom [] Lean 4 Antipode Uniqueness, Primitive S(x) = -x & Degree-3 Moment-Cumulant Inversion

- **Original Paper:** Xing Gao & Yong Yu, [arXiv:2612.03509](https://arxiv.org/abs/2612.03509)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`64fdbd9fd78cb062`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_leaf_hopf_nested_cumulants.py`](src/verify_leaf_hopf_nested_cumulants.py), [`lean/LeafHopfNestedCumulants.lean`](lean/LeafHopfNestedCumulants.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xing Gao and Yong Yu ([arXiv:2612.03509](https://arxiv.org/abs/2612.03509), *Leaf-restriction Hopf algebras on reduced forests and nested cumulants*) construct edge-contraction-free leaf-restriction Hopf algebras on reduced forests, derive a cancellation-free antipode and free primitive basis via admissible leaf partitions, and recover nested cumulants by evaluating primitive elements on partition blocks.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Hopf Antipode Uniqueness, Primitive Antipode Negation & Degree-3 Moment-Cumulant Inversion (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** universal uniqueness of the Hopf antipode in ANY convolution monoid (`S1 * id = 1` and `id * S2 = 1` force `S1 = S2`); (b) **ZERO-AXIOM `[]`** primitive-generator antipode negation `S(x) + x = 0 -> S(x) = -x` for every primitive element; and (c) exact degree-3 moment-to-cumulant Hopf antipode / Mobius inversion bijection for ALL `(k1, k2, k3 : Int)`.
2. **Exact Bell-Number, Coassociativity, Antipode & Degree-4 Moment-Cumulant Audit (Python `0/0/0`):** Verifies Bell numbers `B_0..B_7`, `285` Hopf coassociativity & antipode identities through degree `10`, and `12` exact degree-4 rational moment-cumulant Mobius inversions.
