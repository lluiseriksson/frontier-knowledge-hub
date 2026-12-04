# TarCoNet: Target-conditioned contextual competition for surgical action triplet segmentation: Constructive Lean 4 Universal contextual-competition margin proving whenever the target-conditioned winning triplet strictly beats the runner-up (`sRun < sWin`), competitive margin `sWin - sRun` is strictly positive (`1 <= sWin - sRun` and `sRun + (sWin - sRun) = sWin`)

- **Original Paper:** Yanchong Xue, Wanting Zhang, Lingtao Yu, Guochao Zhang, [arXiv:2612.00924](https://arxiv.org/abs/2612.00924)
- **Date (UTC):** 2026-12-04T12:05:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`da90177ee873f228`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tarconet_comp_gate.py`](src/verify_tarconet_comp_gate.py), [`lean/TarconetCompGate.lean`](lean/TarconetCompGate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yanchong Xue, Wanting Zhang, Lingtao Yu, Guochao Zhang ([arXiv:2612.00924](https://arxiv.org/abs/2612.00924), *TarCoNet: Target-conditioned contextual competition for surgical action triplet segmentation*) study TarCoNet: Target-conditioned contextual competition for surgical action triplet segmentation.

## Our Verified Contribution

1. **Universal contextual-competition margin proving whenever the target-conditioned winning triplet strictly beats the runner-up (`sRun < sWin`), competitive margin `sWin - sRun` is strictly positive (`1 <= sWin - sRun` and `sRun + (sWin - sRun) = sWin`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TarCoNet Target-Conditioned Surgical Competition Winner-Margin Positivity) (Python `0/0/0`, `da90177ee873f228`):** exact-Q/integer verification.
