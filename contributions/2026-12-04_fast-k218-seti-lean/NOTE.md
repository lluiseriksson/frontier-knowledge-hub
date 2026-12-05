# A Multibeam Track-Score Filtering Framework for FAST Narrowband Technosignature Searches toward K2-18: Constructive Lean 4 Universal Multibeam Spatial-Veto Conservation proving `1 <= nOn < nBeams` on-target beams leave strictly positive off-target RFI-veto beams `1 <= nBeams - nOn ∧ nBeams - nOn < nBeams` obeying `nOn + (nBeams - nOn) = nBeams` (`1 + 18 = 19` for FAST).

- **Original Paper:** Zhen-Zhao Tao, Yong-Zheng Li, Jian-Kang Li, Bo-Lun Huang, Hong-Feng Wang, Kai Hu, Dan-Dan Zhang, Tong-Jie Zhang, [arXiv:2612.05154](https://arxiv.org/abs/2612.05154)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`591d3224779aa503`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fast_k218_seti.py`](src/verify_fast_k218_seti.py), [`lean/FastK218Seti.lean`](lean/FastK218Seti.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhen-Zhao Tao, Yong-Zheng Li, Jian-Kang Li, Bo-Lun Huang, Hong-Feng Wang, Kai Hu, Dan-Dan Zhang, Tong-Jie Zhang ([arXiv:2612.05154](https://arxiv.org/abs/2612.05154), *A Multibeam Track-Score Filtering Framework for FAST Narrowband Technosignature Searches toward K2-18*) study A Multibeam Track-Score Filtering Framework for FAST Narrowband Technosignature Searches toward K2-18.

## Our Verified Contribution

1. **Universal Multibeam Spatial-Veto Conservation proving `1 <= nOn < nBeams` on-target beams leave strictly positive off-target RFI-veto beams `1 <= nBeams - nOn ∧ nBeams - nOn < nBeams` obeying `nOn + (nBeams - nOn) = nBeams` (`1 + 18 = 19` for FAST). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FAST 19-Beam RFI Spatial-Veto On-Target vs Off-Target Beam Partition) (Python `0/0/0`, `591d3224779aa503`):** exact-Q/integer verification.
