# Schwinger-Dyson recursion, Gröbner elimination and graph combinatorics: Constructive Lean 4 Universal Grobner Elimination proving irreducible Schwinger-Dyson basis correlators `1 <= nBas` strictly fewer than raw Feynman-graph moments `nRaw` (`nBas < nRaw`) eliminates `nRaw - nBas` dependent moments with `1 ≤ nRaw - nBas`, `nRaw - nBas < nRaw`, and `(nRaw - nBas) + nBas = nRaw`.

- **Original Paper:** Oleg Evnin, [arXiv:2611.34114](https://arxiv.org/abs/2611.34114)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89d3a597a7b4748a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sd_grob_graph.py`](src/verify_sd_grob_graph.py), [`lean/SdGrobGraph.lean`](lean/SdGrobGraph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oleg Evnin ([arXiv:2611.34114](https://arxiv.org/abs/2611.34114), *Schwinger-Dyson recursion, Gröbner elimination and graph combinatorics*) study Schwinger-Dyson recursion, Gröbner elimination and graph combinatorics.

## Our Verified Contribution

1. **Universal Grobner Elimination proving irreducible Schwinger-Dyson basis correlators `1 <= nBas` strictly fewer than raw Feynman-graph moments `nRaw` (`nBas < nRaw`) eliminates `nRaw - nBas` dependent moments with `1 ≤ nRaw - nBas`, `nRaw - nBas < nRaw`, and `(nRaw - nBas) + nBas = nRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Schwinger-Dyson Grobner-Elimination Master-Correlator Basis Reduction) (Python `0/0/0`, `89d3a597a7b4748a`):** exact-Q/integer verification.
