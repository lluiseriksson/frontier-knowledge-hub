# The Rarity of Accreting Protoplanets in the Full VLT/MUSE H$α$ Census: Constructive Lean 4 Universal rarity-census partition proving `nDet + nUpper = nDisk` with `nDet < nUpper` forces detections strictly below half of surveyed protoplanetary disks (`2 * nDet < nDisk`)

- **Original Paper:** Zhuhai Li, Ruobing Dong, Jun Hashimoto, Chen Xie, Haochang Jiang, Myriam Benisty, [arXiv:2612.00183](https://arxiv.org/abs/2612.00183)
- **Date (UTC):** 2026-12-04T07:17:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b71e3f80684e1fb5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_muse_proto_halpha.py`](src/verify_muse_proto_halpha.py), [`lean/MuseProtoHalpha.lean`](lean/MuseProtoHalpha.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhuhai Li, Ruobing Dong, Jun Hashimoto, Chen Xie, Haochang Jiang, Myriam Benisty ([arXiv:2612.00183](https://arxiv.org/abs/2612.00183), *The Rarity of Accreting Protoplanets in the Full VLT/MUSE H$α$ Census*) study The Rarity of Accreting Protoplanets in the Full VLT/MUSE H$α$ Census.

## Our Verified Contribution

1. **Universal rarity-census partition proving `nDet + nUpper = nDisk` with `nDet < nUpper` forces detections strictly below half of surveyed protoplanetary disks (`2 * nDet < nDisk`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLT/MUSE H-Alpha Accreting-Protoplanet Census Rarity Partition) (Python `0/0/0`, `b71e3f80684e1fb5`):** exact-Q/integer verification.
