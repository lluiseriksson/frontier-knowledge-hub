# Cancellation Is Not Reclamation: Cleanup Ownership and Resource Accounting in Software-Agent Evaluation: Constructive Lean 4 Universal Cleanup-Leak Accounting Identity proving that cancelled tasks `nCanc` split into reclaimed `nRecl` and leaked `nLeak` (`nRecl + nLeak = nCanc`) strictly satisfy `nRecl < nCanc` whenever `1 <= nLeak`, and `nLeak = nCanc - nRecl`

- **Original Paper:** You Liu, Quanchao Lu, [arXiv:2612.04803](https://arxiv.org/abs/2612.04803)
- **Date (UTC):** 2026-12-04T18:59:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8efb34c6646843d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cancel_reclaim_agt.py`](src/verify_cancel_reclaim_agt.py), [`lean/CancelReclaimAgt.lean`](lean/CancelReclaimAgt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

You Liu, Quanchao Lu ([arXiv:2612.04803](https://arxiv.org/abs/2612.04803), *Cancellation Is Not Reclamation: Cleanup Ownership and Resource Accounting in Software-Agent Evaluation*) study Cancellation Is Not Reclamation: Cleanup Ownership and Resource Accounting in Software-Agent Evaluation.

## Our Verified Contribution

1. **Universal Cleanup-Leak Accounting Identity proving that cancelled tasks `nCanc` split into reclaimed `nRecl` and leaked `nLeak` (`nRecl + nLeak = nCanc`) strictly satisfy `nRecl < nCanc` whenever `1 <= nLeak`, and `nLeak = nCanc - nRecl` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Agent-Evaluation Cancellation vs Reclamation Resource-Leak Accounting) (Python `0/0/0`, `8efb34c6646843d7`):** exact-Q/integer verification.
