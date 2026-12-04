# Fact-Checking Evaluation Must be Ambiguity-Aware: Constructive Lean 4 Universal Ambiguity-Aware Partition Bound proving nonzero ambiguous claims `nAmbig >= 1` under `nTrue + nFalse + nAmbig = tot` enforce `nTrue + nFalse < tot`

- **Original Paper:** Sukanya Krishna, Dorsaf Sallami, Maimuna S. Majumder, Finale Doshi-Velez, Jean-Francois Godbout, Reihaneh Rabbany, [arXiv:2612.00503](https://arxiv.org/abs/2612.00503)
- **Date (UTC):** 2026-12-04T12:06:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6471998b62b28654`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_factcheck_ambig_cov.py`](src/verify_factcheck_ambig_cov.py), [`lean/FactcheckAmbigCov.lean`](lean/FactcheckAmbigCov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sukanya Krishna, Dorsaf Sallami, Maimuna S. Majumder, Finale Doshi-Velez, Jean-Francois Godbout, Reihaneh Rabbany ([arXiv:2612.00503](https://arxiv.org/abs/2612.00503), *Fact-Checking Evaluation Must be Ambiguity-Aware*) study Fact-Checking Evaluation Must be Ambiguity-Aware.

## Our Verified Contribution

1. **Universal Ambiguity-Aware Partition Bound proving nonzero ambiguous claims `nAmbig >= 1` under `nTrue + nFalse + nAmbig = tot` enforce `nTrue + nFalse < tot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ambiguity-Aware Fact-Checking Label Partition Bound) (Python `0/0/0`, `6471998b62b28654`):** exact-Q/integer verification.
