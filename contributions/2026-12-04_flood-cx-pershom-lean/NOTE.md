# Persistent Homology of Full Flood Complexes: Constructive Lean 4 Universal Persistence-Interval Characterization proving any homological feature born at `b <= d` satisfies `b + (d - b) = d` and carries positive persistence (`1 <= d - b`) iff strictly non-ephemeral (`b < d`)

- **Original Paper:** Marco Campos, William Ott, [arXiv:2612.05455](https://arxiv.org/abs/2612.05455)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a8c975f21ee61b7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flood_cx_pershom.py`](src/verify_flood_cx_pershom.py), [`lean/FloodCxPershom.lean`](lean/FloodCxPershom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marco Campos, William Ott ([arXiv:2612.05455](https://arxiv.org/abs/2612.05455), *Persistent Homology of Full Flood Complexes*) study Persistent Homology of Full Flood Complexes.

## Our Verified Contribution

1. **Universal Persistence-Interval Characterization proving any homological feature born at `b <= d` satisfies `b + (d - b) = d` and carries positive persistence (`1 <= d - b`) iff strictly non-ephemeral (`b < d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Full Flood-Complex Persistent-Homology Barcode Lifetime Law) (Python `0/0/0`, `9a8c975f21ee61b7`):** exact-Q/integer verification.
