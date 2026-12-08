# A proof of Kendall's Markov group conjecture (`arXiv:2612.11188`)

- **Authors:** Daniel Kmita, Carlos Lizama (`math.PR`)
- **Sweep:** `#1891` (`OPP-2026-12-08-19928`) | **Cycle:** `#1891` | **Contrib:** `#18402`
- **Verification:**
  - Exact-Q Python (`python -W error verify_kendall_markov_group_conjecture.py`)
  - Constructive Lean 4.36.0 `Init`-only (`lean/KendallMarkovGroupConjecture.lean`, `20` theorems, `ALL_ZERO_BAD`)
