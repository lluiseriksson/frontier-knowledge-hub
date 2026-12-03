# TorchBeam: Cone Beam CT projection simulation in PyTorch: Constructive Lean 4 Universal Beer-Lambert two-voxel ray-attenuation additivity theorem (`mu, L1, L2 > 0`)

- **Original Paper:** Nikita Moriakov, Efstratios Gavves, Jonathan H. Mason, Carmen Seller-Oria, Jonas Teuwen, Jan-Jakob Sonke, [arXiv:2612.02790](https://arxiv.org/abs/2612.02790)
- **Date (UTC):** 2026-12-03T22:41:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5384bde640739f76`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_torchbeam_cbct.py`](src/verify_torchbeam_cbct.py), [`lean/TorchbeamCbct.lean`](lean/TorchbeamCbct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nikita Moriakov, Efstratios Gavves, Jonathan H. Mason, Carmen Seller-Oria, Jonas Teuwen, Jan-Jakob Sonke ([arXiv:2612.02790](https://arxiv.org/abs/2612.02790), *TorchBeam: Cone Beam CT projection simulation in PyTorch*) study TorchBeam: Cone Beam CT projection simulation in PyTorch.

## Our Verified Contribution

1. **Universal Beer-Lambert two-voxel ray-attenuation additivity theorem (`mu, L1, L2 > 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`TorchBeam` Cone-Beam CT Projection: X-Ray Attenuation Line-Integral Additivity) (Python `0/0/0`, `5384bde640739f76`):** exact-Q/integer verification.
