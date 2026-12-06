# ML-DSA Subkey Recovery with Scarce Leakage (iacr:2026/472, Schubert et al.): Constructive Lean 4.36.0 Entropy Split

- **Original Source:** Carsten Schubert, Niklas Paskarbeit, Jean-Pierre Seifert et al., [iacr:2026/472](https://eprint.iacr.org/2026/472)
- **Date (UTC):** 2026-12-06T03:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2e216368f6d2f874`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mldsa_scarce_leakage.py`](src/verify_mldsa_scarce_leakage.py), [`lean/MldsaScarceLeakage.lean`](lean/MldsaScarceLeakage.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Carsten Schubert, Niklas Paskarbeit, and Jean-Pierre Seifert et al. ([iacr:2026/472](https://eprint.iacr.org/2026/472), *Descent into Broken Trust: Uncovering ML-DSA Subkeys with Scarce Leakage and Local Optimization*) analyze ML-DSA side-channel subkey recovery.

## Our Verified Contribution

1. **Universal ML-DSA Secret-Entropy Recovery Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Lattice Subkey Leakage Audit (Python `0/0/0`, `2e216368f6d2f874`):** exact-Q/integer verification.
