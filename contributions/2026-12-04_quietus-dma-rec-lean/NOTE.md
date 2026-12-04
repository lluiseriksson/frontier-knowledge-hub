# Quietus: Detecting False Finality in DMA Buffer Reclamation: Constructive Lean 4 Universal DMA Reclamation Finality Accounting proving reclaimed buffers `nRecl = nSafe + nFalseFin` with any false-finality event `1 <= nFalseFin` satisfy `nSafe < nRecl ∧ nRecl - nSafe = nFalseFin`

- **Original Paper:** Samarth Narang, Brandon Reagen, [arXiv:2612.04862](https://arxiv.org/abs/2612.04862)
- **Date (UTC):** 2026-12-04T18:59:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6be7fceb6ae5332f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quietus_dma_rec.py`](src/verify_quietus_dma_rec.py), [`lean/QuietusDmaRec.lean`](lean/QuietusDmaRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samarth Narang, Brandon Reagen ([arXiv:2612.04862](https://arxiv.org/abs/2612.04862), *Quietus: Detecting False Finality in DMA Buffer Reclamation*) study Quietus: Detecting False Finality in DMA Buffer Reclamation.

## Our Verified Contribution

1. **Universal DMA Reclamation Finality Accounting proving reclaimed buffers `nRecl = nSafe + nFalseFin` with any false-finality event `1 <= nFalseFin` satisfy `nSafe < nRecl ∧ nRecl - nSafe = nFalseFin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quietus DMA Buffer Reclamation False-Finality Safety-Violation Accounting) (Python `0/0/0`, `6be7fceb6ae5332f`):** exact-Q/integer verification.
