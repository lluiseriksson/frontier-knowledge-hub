# Joint Antenna Selection and Digital Beamforming for Near-Field XL-MIMO: Visibility-Region-Guided Optimization and Graph Neural Networks: Constructive Lean 4 Universal Visibility-Region RF-Power Savings proving selecting `nAct` visible-region antennas while deactivating `nOff >= 1` shadowed antennas (`nAct + nOff = nTot`) strictly cuts RF-chain power `nAct * pRf < nTot * pRf` for `pRf >= 1`

- **Original Paper:** Gabriel Selorm Kobla Awumee, Seraphin F. Kimaryo, Thuan Van Le, Kyungchun Lee, [arXiv:2612.05051](https://arxiv.org/abs/2612.05051)
- **Date (UTC):** 2026-12-04T19:00:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`814225552f17ecf6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xlmimo_vis_ant.py`](src/verify_xlmimo_vis_ant.py), [`lean/XlmimoVisAnt.lean`](lean/XlmimoVisAnt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gabriel Selorm Kobla Awumee, Seraphin F. Kimaryo, Thuan Van Le, Kyungchun Lee ([arXiv:2612.05051](https://arxiv.org/abs/2612.05051), *Joint Antenna Selection and Digital Beamforming for Near-Field XL-MIMO: Visibility-Region-Guided Optimization and Graph Neural Networks*) study Joint Antenna Selection and Digital Beamforming for Near-Field XL-MIMO: Visibility-Region-Guided Optimization and Graph Neural Networks.

## Our Verified Contribution

1. **Universal Visibility-Region RF-Power Savings proving selecting `nAct` visible-region antennas while deactivating `nOff >= 1` shadowed antennas (`nAct + nOff = nTot`) strictly cuts RF-chain power `nAct * pRf < nTot * pRf` for `pRf >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Near-Field XL-MIMO Visibility-Region Antenna-Selection RF-Chain Savings) (Python `0/0/0`, `814225552f17ecf6`):** exact-Q/integer verification.
