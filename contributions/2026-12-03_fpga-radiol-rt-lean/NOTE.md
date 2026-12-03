# Survey on FPGAs in Medical Radiology Applications: Challenges, Architectures and Programming Models: Constructive Lean 4 Universal hard real-time radiology deadline-headroom theorem (`Tfpga < Tcpu ≤ Tframe`)

- **Original Paper:** Daniele Passaretti, Jan Moritz Joseph, Thilo Pionteck, [arXiv:2612.02499](https://arxiv.org/abs/2612.02499)
- **Date (UTC):** 2026-12-03T22:41:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`63a29afd6f9e6d30`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fpga_radiol_rt.py`](src/verify_fpga_radiol_rt.py), [`lean/FpgaRadiolRt.lean`](lean/FpgaRadiolRt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniele Passaretti, Jan Moritz Joseph, Thilo Pionteck ([arXiv:2612.02499](https://arxiv.org/abs/2612.02499), *Survey on FPGAs in Medical Radiology Applications: Challenges, Architectures and Programming Models*) study Survey on FPGAs in Medical Radiology Applications: Challenges, Architectures and Programming Models.

## Our Verified Contribution

1. **Universal hard real-time radiology deadline-headroom theorem (`Tfpga < Tcpu ≤ Tframe`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FPGAs in Medical Radiology: Hard Real-Time Frame-Deadline Headroom Law) (Python `0/0/0`, `63a29afd6f9e6d30`):** exact-Q/integer verification.
