# Dipole Constraints on Dynamical Locality in Stark Fermion Chains: Constructive Lean 4 Universal Dipole-Restricted Spreading Bound proving dipole-suppressed velocity `vDip < vFree` evolved for `1 <= t` steps strictly narrows operator lightcone `t * vDip < t * vFree` by exact `t * (vFree - vDip)`

- **Original Paper:** Cheng Shang, Donghoon Kim, Tomotaka Kuwahara, [arXiv:2612.05813](https://arxiv.org/abs/2612.05813)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b1b83b17617fe631`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stark_dipole_loc.py`](src/verify_stark_dipole_loc.py), [`lean/StarkDipoleLoc.lean`](lean/StarkDipoleLoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cheng Shang, Donghoon Kim, Tomotaka Kuwahara ([arXiv:2612.05813](https://arxiv.org/abs/2612.05813), *Dipole Constraints on Dynamical Locality in Stark Fermion Chains*) study Dipole Constraints on Dynamical Locality in Stark Fermion Chains.

## Our Verified Contribution

1. **Universal Dipole-Restricted Spreading Bound proving dipole-suppressed velocity `vDip < vFree` evolved for `1 <= t` steps strictly narrows operator lightcone `t * vDip < t * vFree` by exact `t * (vFree - vDip)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stark Fermion-Chain Dipole-Constrained Lieb-Robinson Cone Tightening) (Python `0/0/0`, `b1b83b17617fe631`):** exact-Q/integer verification.
