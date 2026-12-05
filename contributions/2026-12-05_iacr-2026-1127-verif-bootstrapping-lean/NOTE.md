# Verifiable Bootstrapping from Lattice-Based Folding (iacr:2026/1127, Deo-Thibault): Constructive Lean 4.36.0 Recursive Lattice IVC Savings

- **Original Source:** Amit Deo, Louis Tremblay Thibault, [iacr:2026/1127](https://eprint.iacr.org/2026/1127)
- **Date (UTC):** 2026-12-05T16:38:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`26fe14f12a868b75`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_verif_boot_lat_ivc.py`](src/verify_verif_boot_lat_ivc.py), [`lean/VerifBootLatIvc.lean`](lean/VerifBootLatIvc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Amit Deo and Louis Tremblay Thibault ([iacr:2026/1127](https://eprint.iacr.org/2026/1127), *Verifiable Bootstrapping from Lattice-based Folding*) construct lattice-IVC verifiable FHE bootstrapping.

## Our Verified Contribution

1. **Universal Lattice-IVC Bootstrapping Proof-Cost Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Verifiable FHE Folding Audit (Python `0/0/0`, `26fe14f12a868b75`):** exact-Q/integer verification.
