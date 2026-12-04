# Sweep #4901 — ChipByChip- Design Study of an Adaptable Automated Sorting System: Constructive Lean 4 Universal Sorting-Bin Conservation proving partitioning inspected chips into accepted `nGood`, rework `nRework`, and rejected `nRej` bins (`nGood + nRework + nRej = nTot`) enforces `nGood <= nTot ∧ nTot - nGood = nRework + nRej` (`arXiv:2612.04783`)

- **Date (UTC):** 2026-12-04T18:59:10Z
- **Original author(s):** Paul Golke, Marcel Lindwedel, Maximilian Linke, Maximilian Zarna, Mohammed Fahad Ali, Dominique Briechle, Marit Briechle-Mathiszig, Tobias Geger, Imama Hafeez, Andreas Rausch ([arXiv:2612.04783](https://arxiv.org/abs/2612.04783))
- **Contribution:** `contributions/2026-12-04_chipbychip-sort-lean` (#4755)
- **Verification:** Python `0/0/0` (`081da46045a15754`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Sorting-Bin Conservation proving partitioning inspected chips into accepted `nGood`, rework `nRework`, and rejected `nRej` bins (`nGood + nRework + nRej = nTot`) enforces `nGood <= nTot ∧ nTot - nGood = nRework + nRej` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ChipByChip Automated Sorting Bin-Partition Yield Conservation) (`0/0/0`):** exact arithmetic audit (`081da46045a15754`).
