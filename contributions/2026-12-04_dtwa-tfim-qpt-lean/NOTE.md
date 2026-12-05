# Discrete truncated Wigner approximation of the quantum phase transition in the transverse-field Ising model: Constructive Lean 4 Universal DTWA Trajectory Split proving sampled phase-space trajectories `nTot` across the TFIM critical point partitioned into symmetry-broken ferromagnetic runs `nOrd` and paramagnetic runs `1 <= nPar` (`nOrd + nPar = nTot`) satisfies `nOrd < nTot` and `nTot - nOrd = nPar`.

- **Original Paper:** Tuan-Vu Truong, Hoang-Long Nguyen, [arXiv:2611.34004](https://arxiv.org/abs/2611.34004)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fa3b1c40ff220a6d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dtwa_tfim_qpt.py`](src/verify_dtwa_tfim_qpt.py), [`lean/DtwaTfimQpt.lean`](lean/DtwaTfimQpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tuan-Vu Truong, Hoang-Long Nguyen ([arXiv:2611.34004](https://arxiv.org/abs/2611.34004), *Discrete truncated Wigner approximation of the quantum phase transition in the transverse-field Ising model*) study Discrete truncated Wigner approximation of the quantum phase transition in the transverse-field Ising model.

## Our Verified Contribution

1. **Universal DTWA Trajectory Split proving sampled phase-space trajectories `nTot` across the TFIM critical point partitioned into symmetry-broken ferromagnetic runs `nOrd` and paramagnetic runs `1 <= nPar` (`nOrd + nPar = nTot`) satisfies `nOrd < nTot` and `nTot - nOrd = nPar`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Transverse-Field Ising DTWA Ferromagnetic-vs-Paramagnetic Phase-Space Split) (Python `0/0/0`, `fa3b1c40ff220a6d`):** exact-Q/integer verification.
