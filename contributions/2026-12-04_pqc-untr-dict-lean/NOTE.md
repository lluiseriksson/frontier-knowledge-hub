# Is training worth it? Matched-budget search over untrained circuits as a baseline for sparse dictionary learning with parameterized quantum-circuit atoms: Constructive Lean 4 Universal Matched-Budget Fair Comparison proving when untrained random search (`nRand * cOne`) and trained PQC optimization (`nTrain * cOpt`) share identical circuit-evaluation budget `nRand * cOne = nTrain * cOpt`, having lower per-atom cost `cOne < cOpt` with `1 <= nTrain` strictly forces exploring more untrained atoms `nTrain < nRand`.

- **Original Paper:** Ashley Stewart Morgan, [arXiv:2612.06036](https://arxiv.org/abs/2612.06036)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9d77d85617baf5b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pqc_untr_dict.py`](src/verify_pqc_untr_dict.py), [`lean/PqcUntrDict.lean`](lean/PqcUntrDict.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ashley Stewart Morgan ([arXiv:2612.06036](https://arxiv.org/abs/2612.06036), *Is training worth it? Matched-budget search over untrained circuits as a baseline for sparse dictionary learning with parameterized quantum-circuit atoms*) study Is training worth it? Matched-budget search over untrained circuits as a baseline for sparse dictionary learning with parameterized quantum-circuit atoms.

## Our Verified Contribution

1. **Universal Matched-Budget Fair Comparison proving when untrained random search (`nRand * cOne`) and trained PQC optimization (`nTrain * cOpt`) share identical circuit-evaluation budget `nRand * cOne = nTrain * cOpt`, having lower per-atom cost `cOne < cOpt` with `1 <= nTrain` strictly forces exploring more untrained atoms `nTrain < nRand`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Matched-Budget Quantum-Circuit Dictionary Evaluation Equality) (Python `0/0/0`, `9d77d85617baf5b2`):** exact-Q/integer verification.
