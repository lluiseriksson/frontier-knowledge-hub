# On Filler Automata: Constructive Lean 4 Universal Product-vs-Sum Excess (nm+1)-(n+m) = (n-1)(m-1) > 0 & Zero-Axiom Prime-Automaton Obstruction

- **Original Paper:** Zhao Shen, Chenghe Xu, [arXiv:2612.04154](https://arxiv.org/abs/2612.04154)
- **Date (UTC):** 2026-12-03T17:02:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`48558912b4b68ec7`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_filler_automata_nm1.py`](src/verify_filler_automata_nm1.py), [`lean/FillerAutomataNm1.lean`](lean/FillerAutomataNm1.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhao Shen, Chenghe Xu ([arXiv:2612.04154](https://arxiv.org/abs/2612.04154), *On Filler Automata*) characterize filler automata and prove coprime counters of moduli n, m >= 2 require exactly n*m + 1 states in a bidirectional filler.

## Our Verified Contribution

1. **Universal Product-vs-Sum Excess (nm+1)-(n+m) = (n-1)(m-1) > 0 & Zero-Axiom Prime-Automaton Obstruction (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Coprime Counter Pair Excess Audit (Python `0/0/0`, `48558912b4b68ec7`):** exact-Q/integer verification.
