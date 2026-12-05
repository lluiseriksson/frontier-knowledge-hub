# Clique-free partitions of square-free and diamond-free graphs: Constructive Lean 4 Universal 3-Coloring Pigeonhole Envelope proving any clique-free vertex partition `p1 + p2 + p3 = V` bounds the largest color class from below by `V <= 3 * max p1 (max p2 p3)` and above by `max p1 (max p2 p3) <= V`

- **Original Paper:** Kamal Santra, [arXiv:2612.04413](https://arxiv.org/abs/2612.04413)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b3c0ffc906659ca7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cliquefree_part.py`](src/verify_cliquefree_part.py), [`lean/CliquefreePart.lean`](lean/CliquefreePart.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kamal Santra ([arXiv:2612.04413](https://arxiv.org/abs/2612.04413), *Clique-free partitions of square-free and diamond-free graphs*) study Clique-free partitions of square-free and diamond-free graphs.

## Our Verified Contribution

1. **Universal 3-Coloring Pigeonhole Envelope proving any clique-free vertex partition `p1 + p2 + p3 = V` bounds the largest color class from below by `V <= 3 * max p1 (max p2 p3)` and above by `max p1 (max p2 p3) <= V` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Clique-Free 3-Partition Vertex-Pigeonhole Cardinality Bound) (Python `0/0/0`, `b3c0ffc906659ca7`):** exact-Q/integer verification.
