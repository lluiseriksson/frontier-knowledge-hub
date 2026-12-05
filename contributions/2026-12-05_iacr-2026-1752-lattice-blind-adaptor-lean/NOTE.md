# Blind Adaptor Signatures from Lattices (iacr:2026/1752, Mohammadali-AlTawy): Constructive Lean 4.36.0 Witness Norm Margin

- **Original Source:** Amin Mohammadali, Riham AlTawy, [iacr:2026/1752](https://eprint.iacr.org/2026/1752)
- **Date (UTC):** 2026-12-05T19:17:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b9e542868e5403a`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lattice_blind_adaptor.py`](src/verify_lattice_blind_adaptor.py), [`lean/LatticeBlindAdaptor.lean`](lean/LatticeBlindAdaptor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Amin Mohammadali and Riham AlTawy ([iacr:2026/1752](https://eprint.iacr.org/2026/1752), *Blind Adaptor Signatures from Lattices*) realize post-quantum blind adaptor signatures under Module-SIS/LWE.

## Our Verified Contribution

1. **Universal Pre-Signature Adaptor Witness Margin Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Lattice Blind Adaptor Norm Audit (Python `0/0/0`, `0b9e542868e5403a`):** exact-Q/integer verification.
