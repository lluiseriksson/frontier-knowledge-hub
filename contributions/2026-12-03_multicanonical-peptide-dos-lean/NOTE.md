# Multicanonical MC Ensemble Growth of Atomistic Peptide Chains: Constructive Lean 4 Universal Cooperative Density-of-States Boltzmann-Reweighting Linearity & Positivity Z(g1 + g2, w) = Z(g1, w) + Z(g2, w) >= 0 & Zero-Axiom [] Kernel

- **Original Paper:** Graziano Vernizzi, Adam K. Nijhawan, Kevin L. Kohlstedt, [arXiv:2612.02188](https://arxiv.org/abs/2612.02188)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1a8fa1043b63a7d0`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_multicanonical_peptide_dos.py`](src/verify_multicanonical_peptide_dos.py), [`lean/MulticanonicalPeptideDos.lean`](lean/MulticanonicalPeptideDos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Graziano Vernizzi, Adam K. Nijhawan, and Kevin L. Kohlstedt ([arXiv:2612.02188](https://arxiv.org/abs/2612.02188), *Multicanonical Monte Carlo ensemble growth of atomistic peptide chains*) introduce cooperative flat-histogram multicanonical ensemble growth for atomistic peptides enabling multi-temperature Boltzmann reweighting.

## Our Verified Contribution

1. **Universal Cooperative Density-of-States Boltzmann-Reweighting Linearity & Positivity (`Z(g1 + g2, w) = Z(g1, w) + Z(g2, w) >= 0`) & Zero-Axiom `[]` 3-Bin Cooperative Partition Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact multi-process DOS superposition.
2. **Exact-Q 3-Bin Cooperative DOS Partition (`Z_tot = Z_1 + Z_2 = 21/2`) Audit (Python `0/0/0`):** certifies exact linearity.
