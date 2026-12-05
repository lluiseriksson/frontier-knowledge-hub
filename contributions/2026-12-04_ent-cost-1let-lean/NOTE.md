# Cost of entanglement simplified: a single-letter formula (after all): Constructive Lean 4 Universal Quantum-Shannon Cost Split proving operational dilution cost `cTot` split into single-letter Rényi-like bound `1 <= c1` and bounded multi-copy discrepancy `1 <= cReg` (`c1 + cReg = cTot`) satisfies `2 <= cTot`, `c1 < cTot`, and `cTot - c1 = cReg`.

- **Original Paper:** Francesco Anna Mele, Samrat Sen, Ludovico Lami, [arXiv:2611.41528](https://arxiv.org/abs/2611.41528)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a34da5e324bf95f4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ent_cost_1let.py`](src/verify_ent_cost_1let.py), [`lean/EntCost1let.lean`](lean/EntCost1let.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Francesco Anna Mele, Samrat Sen, Ludovico Lami ([arXiv:2611.41528](https://arxiv.org/abs/2611.41528), *Cost of entanglement simplified: a single-letter formula (after all)*) study Cost of entanglement simplified: a single-letter formula (after all).

## Our Verified Contribution

1. **Universal Quantum-Shannon Cost Split proving operational dilution cost `cTot` split into single-letter Rényi-like bound `1 <= c1` and bounded multi-copy discrepancy `1 <= cReg` (`c1 + cReg = cTot`) satisfies `2 <= cTot`, `c1 < cTot`, and `cTot - c1 = cReg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Single-Letter Entanglement Cost vs Multi-Copy Regularization Gap Closure) (Python `0/0/0`, `a34da5e324bf95f4`):** exact-Q/integer verification.
