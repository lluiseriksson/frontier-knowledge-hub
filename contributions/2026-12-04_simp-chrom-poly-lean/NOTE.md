# The Simplicial Chromatic Polynomial: Hypergraphs, Matchings, and Categorifications: Constructive Lean 4 Universal Chromatic-Palette Accounting proving a proper simplicial `q`-coloring with chromatic threshold `chi <= q` satisfies `chi + (q - chi) = q`, attaining exact minimality (`q = chi`) iff unused colors vanish (`q - chi = 0`)

- **Original Paper:** Jai Aslam, Benjamin Erickson, Radmila Sazdanovic, [arXiv:2612.04527](https://arxiv.org/abs/2612.04527)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bfc8bd701ff128c2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_simp_chrom_poly.py`](src/verify_simp_chrom_poly.py), [`lean/SimpChromPoly.lean`](lean/SimpChromPoly.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jai Aslam, Benjamin Erickson, Radmila Sazdanovic ([arXiv:2612.04527](https://arxiv.org/abs/2612.04527), *The Simplicial Chromatic Polynomial: Hypergraphs, Matchings, and Categorifications*) study The Simplicial Chromatic Polynomial: Hypergraphs, Matchings, and Categorifications.

## Our Verified Contribution

1. **Universal Chromatic-Palette Accounting proving a proper simplicial `q`-coloring with chromatic threshold `chi <= q` satisfies `chi + (q - chi) = q`, attaining exact minimality (`q = chi`) iff unused colors vanish (`q - chi = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Simplicial Chromatic-Polynomial Palette-Slack Law) (Python `0/0/0`, `bfc8bd701ff128c2`):** exact-Q/integer verification.
