# Cyclo: Lightweight Lattice-Based Folding via Partial Range Checks (iacr:2026/359, Garreta et al.): Constructive Lean 4.36.0 Witness-Decomposition Savings

- **Original Source:** Albert Garreta, Helger Lipmaa, Urmas Luhaäär, Michał Osadnik, [iacr:2026/359](https://eprint.iacr.org/2026/359)
- **Date (UTC):** 2026-12-05T16:38:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10dccf222471d5ef`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cyclo_lattice_fold_range.py`](src/verify_cyclo_lattice_fold_range.py), [`lean/CycloLatticeFoldRange.lean`](lean/CycloLatticeFoldRange.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Albert Garreta, Helger Lipmaa, Urmas Luhaäär, and Michał Osadnik ([iacr:2026/359](https://eprint.iacr.org/2026/359), *Cyclo: Lightweight Lattice-based Folding via Partial Range Checks*) compress lattice folding verification via partial range checks.

## Our Verified Contribution

1. **Universal Partial-Range-Check Folding Witness Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Range-Constraint Savings Audit (Python `0/0/0`, `10dccf222471d5ef`):** exact-Q/integer verification.
