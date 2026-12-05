# Sweep #7481 — Schwinger-Dyson recursion, Gröbner elimination and graph combinatorics: Constructive Lean 4 Universal Grobner Elimination proving irreducible Schwinger-Dyson basis correlators `1 <= nBas` strictly fewer than raw Feynman-graph moments `nRaw` (`nBas < nRaw`) eliminates `nRaw - nBas` dependent moments with `1 ≤ nRaw - nBas`, `nRaw - nBas < nRaw`, and `(nRaw - nBas) + nBas = nRaw`. (`arXiv:2611.34114`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Oleg Evnin ([arXiv:2611.34114](https://arxiv.org/abs/2611.34114))
- **Contribution:** `contributions/2026-12-04_sd-grob-graph-lean` (#7213)
- **Verification:** Python `0/0/0` (`89d3a597a7b4748a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Grobner Elimination proving irreducible Schwinger-Dyson basis correlators `1 <= nBas` strictly fewer than raw Feynman-graph moments `nRaw` (`nBas < nRaw`) eliminates `nRaw - nBas` dependent moments with `1 ≤ nRaw - nBas`, `nRaw - nBas < nRaw`, and `(nRaw - nBas) + nBas = nRaw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Schwinger-Dyson Grobner-Elimination Master-Correlator Basis Reduction) (`0/0/0`):** exact arithmetic audit (`89d3a597a7b4748a`).
