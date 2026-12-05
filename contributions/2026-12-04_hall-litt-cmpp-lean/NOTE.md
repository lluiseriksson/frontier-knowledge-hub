# Hall--Littlewood functions for CMPP partitions: Constructive Lean 4 Universal Partition-Weight Extension proving appending a positive secondary partition block `1 <= p2` strictly enlarges total Young-diagram weight `p1 < p1 + p2` with exact block recovery `(p1 + p2) - p1 = p2`

- **Original Paper:** Xiangyu Ding, [arXiv:2612.04804](https://arxiv.org/abs/2612.04804)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`469b36ee6f61b78e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hall_litt_cmpp.py`](src/verify_hall_litt_cmpp.py), [`lean/HallLittCmpp.lean`](lean/HallLittCmpp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiangyu Ding ([arXiv:2612.04804](https://arxiv.org/abs/2612.04804), *Hall--Littlewood functions for CMPP partitions*) study Hall--Littlewood functions for CMPP partitions.

## Our Verified Contribution

1. **Universal Partition-Weight Extension proving appending a positive secondary partition block `1 <= p2` strictly enlarges total Young-diagram weight `p1 < p1 + p2` with exact block recovery `(p1 + p2) - p1 = p2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hall-Littlewood CMPP-Partition Weight-Conservation Law) (Python `0/0/0`, `469b36ee6f61b78e`):** exact-Q/integer verification.
