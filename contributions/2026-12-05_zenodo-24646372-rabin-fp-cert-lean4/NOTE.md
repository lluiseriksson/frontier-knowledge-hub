# kronecker-fp-cert v2.0.0: Composite-Degree Rabin Irreducibility in Lean 4 (zenodo:24646372, Kadlec): Constructive Lean 4.36.0 Pure-Kernel Check Split

- **Original Source:** Robert Kadlec, [zenodo:24646372](https://zenodo.org/records/24646372)
- **Date (UTC):** 2026-12-05T18:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02ac6101d9f1f626`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_rabin_fp_cert_lean4.py`](src/verify_rabin_fp_cert_lean4.py), [`lean/RabinFpCertLean4.lean`](lean/RabinFpCertLean4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Robert Kadlec ([zenodo:24646372](https://zenodo.org/records/24646372), DOI `10.5281/zenodo.24646372`, *kronecker-fp-cert v2.0.0: General Composite-Degree Rabin Irreducibility and Pure-Kernel F_p[X] Certification in Lean 4*) mechanizes finite-field irreducibility certificates in Lean 4.

## Our Verified Contribution

1. **Universal Rabin Composite-Degree Certificate Step Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Frobenius-and-GCD Obligation Audit (Python `0/0/0`, `02ac6101d9f1f626`):** exact-Q/integer verification.
