# Black Holes & Quasinormal Modes in Scalar-Tensor EFT: Constructive Lean 4 Universal Regge-Wheeler Barrier Positivity, Chandrasekhar Darboux Isospectrality & Zero-Axiom [] Photon-Sphere / Dim-8 EFT Kernel

- **Original Paper:** Shin'ichi Hirano, Masashi Kimura & Masahide Yamaguchi, [arXiv:2611.39472](https://arxiv.org/abs/2611.39472)
- **Date (UTC):** 2026-12-03T07:03:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7699bdde2cbbba3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_blackhole_qnm_scalar_tensor_eft.py`](src/verify_blackhole_qnm_scalar_tensor_eft.py), [`lean/BlackHoleQNMScalarTensorEFT.lean`](lean/BlackHoleQNMScalarTensorEFT.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shin'ichi Hirano, Masashi Kimura, and Masahide Yamaguchi ([arXiv:2611.39472](https://arxiv.org/abs/2611.39472), *Black Holes and Quasinormal Modes in Scalar-Tensor Effective Field Theory*) construct black holes and analyze odd/even quasinormal mode perturbations in covariant scalar-tensor EFT up to mass dimension eight.

## Our Verified Contribution

1. **Universal Regge-Wheeler Barrier Positivity (`r > 2M, l >= 2`), Chandrasekhar Darboux Splitting & Zero-Axiom `[]` Photon-Sphere/EFT-Dim-8 Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal horizon vanishing `rwNum 2 l = 0` and strict exterior positivity `rwNum r l > 0` for ALL `r > 2` and `l >= 2`; (b) universal Chandrasekhar Darboux superpotential splitting identity `V_+ - V_- = 2*dW`; and (c) **ZERO-AXIOM `[]`** exact quadrupole `l = 2` photon-sphere values `V_RW(3) = 4/27`, `V_Z(3) = 110/729`, and dim-8 EFT shift `1/65610`.
2. **45-Point Exact Rational Chandrasekhar Darboux Isospectrality (`V_RW` vs `V_Z`, `l = 2, 3, 4`) & Dim-8 EFT Audit (Python `0/0/0`):** Verifies exact Darboux isospectrality across 15 rational radii x 3 multipoles (`45/45`) and explicit `O(1/r^7)` dim-8 EFT isospectrality breaking.
