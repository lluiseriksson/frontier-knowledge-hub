# Talk to look: Modulating spiking-based visual attention through keyword spotting on FPGA: Constructive Lean 4 Universal neuromorphic-sparsity energy bound proving sparse synaptic spike count (`nSpk < nDen`) strictly lowers dynamic FPGA switching energy at every positive energy-per-op `1 <= E` (`E * nSpk < E * nDen`)

- **Original Paper:** Rayane Rocha, Paolo Ritirato, Piotr Wzorek, Tomasz Kryjak, Karla Stepanova, Giulia D Angelo, [arXiv:2612.02074](https://arxiv.org/abs/2612.02074)
- **Date (UTC):** 2026-12-04T09:44:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7ddbc3f9c2d6dfe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spiking_fpga_kws.py`](src/verify_spiking_fpga_kws.py), [`lean/SpikingFpgaKws.lean`](lean/SpikingFpgaKws.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rayane Rocha, Paolo Ritirato, Piotr Wzorek, Tomasz Kryjak, Karla Stepanova, Giulia D Angelo ([arXiv:2612.02074](https://arxiv.org/abs/2612.02074), *Talk to look: Modulating spiking-based visual attention through keyword spotting on FPGA*) study Talk to look: Modulating spiking-based visual attention through keyword spotting on FPGA.

## Our Verified Contribution

1. **Universal neuromorphic-sparsity energy bound proving sparse synaptic spike count (`nSpk < nDen`) strictly lowers dynamic FPGA switching energy at every positive energy-per-op `1 <= E` (`E * nSpk < E * nDen`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FPGA Spiking Visual-Attention Neuromorphic Event-Sparsity Energy Dominance) (Python `0/0/0`, `c7ddbc3f9c2d6dfe`):** exact-Q/integer verification.
