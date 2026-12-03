# Common Decoherence Sweet-Spots in Hole Spin Qubits: Constructive Lean 4 Universal Aligned-Axis Common Sweet-Spot Invariance, Universal Zeeman-Splitting Nonnegativity & Zero-Axiom [] Two-Qubit 45-Degree Sweet-Spot Kernel

- **Original Paper:** Federico Poggiali, Marion Bassi, Cornelius Carlsson, Dario Denora, Lucas E. A. Stehouwer, Davide Costa, Davide Degli Esposti, Menno Veldhorst, Asser Elsayed, Giordano Scappucci, [arXiv:2612.04055](https://arxiv.org/abs/2612.04055)
- **Date (UTC):** 2026-12-03T11:43:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4f0448ee4094f32c`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hole_qubit_sweet_spots.py`](src/verify_hole_qubit_sweet_spots.py), [`lean/HoleQubitSweetSpots.lean`](lean/HoleQubitSweetSpots.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Federico Poggiali, Marion Bassi, Cornelius Carlsson, Dario Denora, Lucas E. A. Stehouwer, Davide Costa, Davide Degli Esposti, Menno Veldhorst, Asser Elsayed, and Giordano Scappucci ([arXiv:2612.04055](https://arxiv.org/abs/2612.04055), *Common decoherence sweet-spots in hole spin qubits with aligned quantization axes*) demonstrate shared first-order charge-noise decoherence sweet spots across hole spin qubits with aligned `g`-tensor quantization axes.

## Our Verified Contribution

1. **Universal Aligned-Axis Common Decoherence Sweet-Spot Invariance (`s_x1 B_x^2 + s_z1 B_z^2 = 0 -> (k s_x1) B_x^2 + (k s_z1) B_z^2 = 0`), Universal 3-Axis Zeeman Splitting Nonnegativity `(g_x B_x)^2 + (g_y B_y)^2 + (g_z B_z)^2 >= 0` & Zero-Axiom `[]` Two-Qubit Shared 45-Degree Sweet-Spot Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact simultaneous cancellation of linear charge-noise dephasing.
2. **Two-Qubit Common Sweet-Spot (`d(E_Z^2)/dV = 0`), Off-Sweet-Spot Dephasing (`24 != 0`) & `g`-Tensor Sensitivity Scale-Invariance Audit (Python `0/0/0`):** certifies exact rational Zeeman-gradient cancellation.
