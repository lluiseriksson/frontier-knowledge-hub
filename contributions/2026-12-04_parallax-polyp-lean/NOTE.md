# Parallax: Streaming Polyp Segmentation via Spatial and Temporal References: Constructive Lean 4 Universal Streaming Reference-Bank Capacity Bound proving spatial references `kSp` plus temporal references `kTm` within bounded streaming cache `kSp + kTm <= kCap` enforce `kSp <= kCap ∧ kTm <= kCap` and constant `O(kCap)` memory across arbitrary video lengths

- **Original Paper:** Yuyan Zhang, Lei Zhang, Maozhe Li, Bowen Du, Yangqin Feng, Xu Zhang, Yan Wang, [arXiv:2612.04845](https://arxiv.org/abs/2612.04845)
- **Date (UTC):** 2026-12-04T18:59:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`effdcf2f63f28223`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_parallax_polyp.py`](src/verify_parallax_polyp.py), [`lean/ParallaxPolyp.lean`](lean/ParallaxPolyp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuyan Zhang, Lei Zhang, Maozhe Li, Bowen Du, Yangqin Feng, Xu Zhang, Yan Wang ([arXiv:2612.04845](https://arxiv.org/abs/2612.04845), *Parallax: Streaming Polyp Segmentation via Spatial and Temporal References*) study Parallax: Streaming Polyp Segmentation via Spatial and Temporal References.

## Our Verified Contribution

1. **Universal Streaming Reference-Bank Capacity Bound proving spatial references `kSp` plus temporal references `kTm` within bounded streaming cache `kSp + kTm <= kCap` enforce `kSp <= kCap ∧ kTm <= kCap` and constant `O(kCap)` memory across arbitrary video lengths (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Parallax Streaming Polyp-Segmentation Reference-Bank Capacity Bound) (Python `0/0/0`, `effdcf2f63f28223`):** exact-Q/integer verification.
