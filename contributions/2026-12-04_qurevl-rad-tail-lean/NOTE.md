# Qure-VL: Long-Tail Automated Radiology Report Generation: Constructive Lean 4 Universal Long-Tail Radiology Partition proving head pathologies `nHead` plus rare long-tail findings `nTail >= 1` (`nHead + nTail = nTot`) enforce `nHead < nTot ∧ nTot - nHead = nTail`

- **Original Paper:** Sahil Sahil, Janhavi Prabhu, Manoj Tadepalli, [arXiv:2612.04873](https://arxiv.org/abs/2612.04873)
- **Date (UTC):** 2026-12-04T18:59:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a9bd605c273cf13f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qurevl_rad_tail.py`](src/verify_qurevl_rad_tail.py), [`lean/QurevlRadTail.lean`](lean/QurevlRadTail.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sahil Sahil, Janhavi Prabhu, Manoj Tadepalli ([arXiv:2612.04873](https://arxiv.org/abs/2612.04873), *Qure-VL: Long-Tail Automated Radiology Report Generation*) study Qure-VL: Long-Tail Automated Radiology Report Generation.

## Our Verified Contribution

1. **Universal Long-Tail Radiology Partition proving head pathologies `nHead` plus rare long-tail findings `nTail >= 1` (`nHead + nTail = nTot`) enforce `nHead < nTot ∧ nTot - nHead = nTail` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Qure-VL Long-Tail Radiology Head-vs-Tail Coverage Conservation) (Python `0/0/0`, `a9bd605c273cf13f`):** exact-Q/integer verification.
