# ChipByChip- Design Study of an Adaptable Automated Sorting System: Constructive Lean 4 Universal Sorting-Bin Conservation proving partitioning inspected chips into accepted `nGood`, rework `nRework`, and rejected `nRej` bins (`nGood + nRework + nRej = nTot`) enforces `nGood <= nTot ∧ nTot - nGood = nRework + nRej`

- **Original Paper:** Paul Golke, Marcel Lindwedel, Maximilian Linke, Maximilian Zarna, Mohammed Fahad Ali, Dominique Briechle, Marit Briechle-Mathiszig, Tobias Geger, Imama Hafeez, Andreas Rausch, [arXiv:2612.04783](https://arxiv.org/abs/2612.04783)
- **Date (UTC):** 2026-12-04T18:59:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`081da46045a15754`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chipbychip_sort.py`](src/verify_chipbychip_sort.py), [`lean/ChipbychipSort.lean`](lean/ChipbychipSort.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paul Golke, Marcel Lindwedel, Maximilian Linke, Maximilian Zarna, Mohammed Fahad Ali, Dominique Briechle, Marit Briechle-Mathiszig, Tobias Geger, Imama Hafeez, Andreas Rausch ([arXiv:2612.04783](https://arxiv.org/abs/2612.04783), *ChipByChip- Design Study of an Adaptable Automated Sorting System*) study ChipByChip- Design Study of an Adaptable Automated Sorting System.

## Our Verified Contribution

1. **Universal Sorting-Bin Conservation proving partitioning inspected chips into accepted `nGood`, rework `nRework`, and rejected `nRej` bins (`nGood + nRework + nRej = nTot`) enforces `nGood <= nTot ∧ nTot - nGood = nRework + nRej` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ChipByChip Automated Sorting Bin-Partition Yield Conservation) (Python `0/0/0`, `081da46045a15754`):** exact-Q/integer verification.
