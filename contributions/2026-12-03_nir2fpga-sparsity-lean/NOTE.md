# NIR2FPGA: Compiling Dataflow Accelerators from the Neuromorphic Intermediate Representation: Constructive Lean 4 Universal neuromorphic event-sparsity energy-savings theorem (`E_sparse = Nact * eop`)

- **Original Paper:** Michail Rontionov, Francisco Ayala Le Brun, Nassim Beladel, David Thomas, Charlotte Frenkel, Jens Egholm Pedersen, [arXiv:2612.04296](https://arxiv.org/abs/2612.04296)
- **Date (UTC):** 2026-12-03T22:41:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ad575d85bbc3d69f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nir2fpga_sparsity.py`](src/verify_nir2fpga_sparsity.py), [`lean/Nir2fpgaSparsity.lean`](lean/Nir2fpgaSparsity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michail Rontionov, Francisco Ayala Le Brun, Nassim Beladel, David Thomas, Charlotte Frenkel, Jens Egholm Pedersen ([arXiv:2612.04296](https://arxiv.org/abs/2612.04296), *NIR2FPGA: Compiling Dataflow Accelerators from the Neuromorphic Intermediate Representation*) study NIR2FPGA: Compiling Dataflow Accelerators from the Neuromorphic Intermediate Representation.

## Our Verified Contribution

1. **Universal neuromorphic event-sparsity energy-savings theorem (`E_sparse = Nact * eop`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`NIR2FPGA` Neuromorphic Dataflow Accelerators: Event-Sparsity Energy Savings) (Python `0/0/0`, `ad575d85bbc3d69f`):** exact-Q/integer verification.
