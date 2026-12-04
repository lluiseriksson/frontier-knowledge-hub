# Sweep #4944 — Quietus: Detecting False Finality in DMA Buffer Reclamation: Constructive Lean 4 Universal DMA Reclamation Finality Accounting proving reclaimed buffers `nRecl = nSafe + nFalseFin` with any false-finality event `1 <= nFalseFin` satisfy `nSafe < nRecl ∧ nRecl - nSafe = nFalseFin` (`arXiv:2612.04862`)

- **Date (UTC):** 2026-12-04T18:59:26Z
- **Original author(s):** Samarth Narang, Brandon Reagen ([arXiv:2612.04862](https://arxiv.org/abs/2612.04862))
- **Contribution:** `contributions/2026-12-04_quietus-dma-rec-lean` (#4798)
- **Verification:** Python `0/0/0` (`6be7fceb6ae5332f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal DMA Reclamation Finality Accounting proving reclaimed buffers `nRecl = nSafe + nFalseFin` with any false-finality event `1 <= nFalseFin` satisfy `nSafe < nRecl ∧ nRecl - nSafe = nFalseFin` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Quietus DMA Buffer Reclamation False-Finality Safety-Violation Accounting) (`0/0/0`):** exact arithmetic audit (`6be7fceb6ae5332f`).
