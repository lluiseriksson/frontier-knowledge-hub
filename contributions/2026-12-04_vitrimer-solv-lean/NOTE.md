# Solvent-Mediated Disintegration of a Vitrimer Network: Constructive Lean 4 Universal Dynamic-Crosslink Balance proving total initial covalent crosslinks `bTot` partitioned into solvent-exchanged cleaved bonds `bClv` and surviving intact network crosslinks `1 <= bInt` (`bClv + bInt = bTot`) satisfies `bClv < bTot` and `bTot - bClv = bInt`.

- **Original Paper:** Manoj K Patel, Tarak K Patra, [arXiv:2611.33770](https://arxiv.org/abs/2611.33770)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e145cf00ba3ad07`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vitrimer_solv.py`](src/verify_vitrimer_solv.py), [`lean/VitrimerSolv.lean`](lean/VitrimerSolv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manoj K Patel, Tarak K Patra ([arXiv:2611.33770](https://arxiv.org/abs/2611.33770), *Solvent-Mediated Disintegration of a Vitrimer Network*) study Solvent-Mediated Disintegration of a Vitrimer Network.

## Our Verified Contribution

1. **Universal Dynamic-Crosslink Balance proving total initial covalent crosslinks `bTot` partitioned into solvent-exchanged cleaved bonds `bClv` and surviving intact network crosslinks `1 <= bInt` (`bClv + bInt = bTot`) satisfies `bClv < bTot` and `bTot - bClv = bInt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Vitrimer Polymer-Network Solvent-Mediated Dynamic-Bond Cleavage Conservation) (Python `0/0/0`, `9e145cf00ba3ad07`):** exact-Q/integer verification.
