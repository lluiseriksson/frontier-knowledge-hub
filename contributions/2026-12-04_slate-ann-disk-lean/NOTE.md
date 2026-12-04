# Slate-ANN: A Scalable Locality-Aware Traversal Engine for Disk-Backed Approximate Nearest Neighbor Search: Constructive Lean 4 Universal Disk-I/O Locality Savings proving positive eliminated page reads `saved >= 1` under `ioLoc + saved = ioRand` enforce `ioLoc < ioRand`

- **Original Paper:** Anirudh Ganesh, [arXiv:2612.00002](https://arxiv.org/abs/2612.00002)
- **Date (UTC):** 2026-12-04T12:06:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9eb0ef755cc2708c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_slate_ann_disk.py`](src/verify_slate_ann_disk.py), [`lean/SlateAnnDisk.lean`](lean/SlateAnnDisk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anirudh Ganesh ([arXiv:2612.00002](https://arxiv.org/abs/2612.00002), *Slate-ANN: A Scalable Locality-Aware Traversal Engine for Disk-Backed Approximate Nearest Neighbor Search*) study Slate-ANN: A Scalable Locality-Aware Traversal Engine for Disk-Backed Approximate Nearest Neighbor Search.

## Our Verified Contribution

1. **Universal Disk-I/O Locality Savings proving positive eliminated page reads `saved >= 1` under `ioLoc + saved = ioRand` enforce `ioLoc < ioRand` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Slate-ANN Disk-Backed Locality-Aware Page-Read Reduction Bound) (Python `0/0/0`, `9eb0ef755cc2708c`):** exact-Q/integer verification.
