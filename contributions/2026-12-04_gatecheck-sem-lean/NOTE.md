# GateCheck: Executable Semantic Contracts for Silent Failures in Learned Gates and Attention Components: Constructive Lean 4 Universal Semantic-Contract Fault Conservation proving contract-caught plus silent failures `nCaught + nSilent = nFaults` enforce `nCaught <= nFaults ∧ nFaults - nCaught = nSilent`

- **Original Paper:** Siddhant Agarwal, [arXiv:2612.04394](https://arxiv.org/abs/2612.04394)
- **Date (UTC):** 2026-12-04T18:58:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f388736cd003e53c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gatecheck_sem.py`](src/verify_gatecheck_sem.py), [`lean/GatecheckSem.lean`](lean/GatecheckSem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Siddhant Agarwal ([arXiv:2612.04394](https://arxiv.org/abs/2612.04394), *GateCheck: Executable Semantic Contracts for Silent Failures in Learned Gates and Attention Components*) study GateCheck: Executable Semantic Contracts for Silent Failures in Learned Gates and Attention Components.

## Our Verified Contribution

1. **Universal Semantic-Contract Fault Conservation proving contract-caught plus silent failures `nCaught + nSilent = nFaults` enforce `nCaught <= nFaults ∧ nFaults - nCaught = nSilent` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GateCheck Executable Semantic-Contract Silent-Failure Partition) (Python `0/0/0`, `f388736cd003e53c`):** exact-Q/integer verification.
