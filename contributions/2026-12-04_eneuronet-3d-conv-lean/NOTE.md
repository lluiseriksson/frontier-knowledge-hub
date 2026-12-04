# E-NeuroNet: An Efficient 3D Convolutional Neural Network for Fast and Accurate Segmentation of Neuroimages: Constructive Lean 4 Universal 3D separable-convolution dominance proving for any 3D kernel volume `3 <= K`, input channels `1 <= Cin`, and output channels `2 <= Cout`, depthwise-plus-pointwise parameters strictly beat standard 3D convolution (`K * Cin + Cin * Cout < K * Cin * Cout`)

- **Original Paper:** Gaurav Oberoi, Uma S. Ranjan, Phaneendra K. Yalavarthy, Alzheimer's Disease Neuroimaging Initiative, [arXiv:2612.01606](https://arxiv.org/abs/2612.01606)
- **Date (UTC):** 2026-12-04T09:45:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b96a0c31956025b3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eneuronet_3d_conv.py`](src/verify_eneuronet_3d_conv.py), [`lean/Eneuronet3dConv.lean`](lean/Eneuronet3dConv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gaurav Oberoi, Uma S. Ranjan, Phaneendra K. Yalavarthy, Alzheimer's Disease Neuroimaging Initiative ([arXiv:2612.01606](https://arxiv.org/abs/2612.01606), *E-NeuroNet: An Efficient 3D Convolutional Neural Network for Fast and Accurate Segmentation of Neuroimages*) study E-NeuroNet: An Efficient 3D Convolutional Neural Network for Fast and Accurate Segmentation of Neuroimages.

## Our Verified Contribution

1. **Universal 3D separable-convolution dominance proving for any 3D kernel volume `3 <= K`, input channels `1 <= Cin`, and output channels `2 <= Cout`, depthwise-plus-pointwise parameters strictly beat standard 3D convolution (`K * Cin + Cin * Cout < K * Cin * Cout`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (E-NeuroNet Factorized 3D Neuroimage Convolution Efficiency) (Python `0/0/0`, `b96a0c31956025b3`):** exact-Q/integer verification.
