# Packing sufficiently large graphs with one bounded maximum degree: Constructive Lean 4 Universal Edge-Disjoint Packing Bound proving edge-disjoint graphs `(e1, e2)` with `1 <= e2` and `e1 + e2 <= eMax` strictly satisfy `e1 < eMax` with exact unpacked-edge slack `(e1 + e2) + (eMax - (e1 + e2)) = eMax`

- **Original Paper:** Jifu Lin, Heng Yang, [arXiv:2612.05794](https://arxiv.org/abs/2612.05794)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4658d1b9eceaa16a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_graph_pack_bdd.py`](src/verify_graph_pack_bdd.py), [`lean/GraphPackBdd.lean`](lean/GraphPackBdd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jifu Lin, Heng Yang ([arXiv:2612.05794](https://arxiv.org/abs/2612.05794), *Packing sufficiently large graphs with one bounded maximum degree*) study Packing sufficiently large graphs with one bounded maximum degree.

## Our Verified Contribution

1. **Universal Edge-Disjoint Packing Bound proving edge-disjoint graphs `(e1, e2)` with `1 <= e2` and `e1 + e2 <= eMax` strictly satisfy `e1 < eMax` with exact unpacked-edge slack `(e1 + e2) + (eMax - (e1 + e2)) = eMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Edge-Disjoint Graph-Packing Capacity Conservation Law) (Python `0/0/0`, `4658d1b9eceaa16a`):** exact-Q/integer verification.
