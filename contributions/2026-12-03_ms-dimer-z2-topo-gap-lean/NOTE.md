# Moessner--Sondhi Quantum Dimer Model (Z_2 Topological Order): Constructive Lean 4 Zero-Axiom [] Z_2 x Z_2 Sector Self-Involution & Commutativity + Universal Spectral Gap Positivity t*min(g, a*lam*N) > 0

- **Original Paper:** Yuanda Xu, [arXiv:2612.02204](https://arxiv.org/abs/2612.02204)
- **Date (UTC):** 2026-12-03T15:43:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`06b5fd8c39bcd911`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ms_dimer_z2_topo_gap.py`](src/verify_ms_dimer_z2_topo_gap.py), [`lean/MsDimerZ2TopoGap.lean`](lean/MsDimerZ2TopoGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuanda Xu ([arXiv:2612.02204](https://arxiv.org/abs/2612.02204), *Spectral gap, stability, and Z_2 topological order for triangular-lattice Rokhsar-Kivelson and Moessner-Sondhi quantum dimer models*) proves a gapped Z_2 topological liquid phase with 4-fold Rep D(Z_2) ground-state degeneracy and spectral gap t*min(g, a*lam*N) > 0.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal `Z_2 × Z_2` Torus Winding-Sector Self-Involution (`s ⊕ s = (false, false)`) & Commutativity + Universal `min`-Spectral-Gap Positivity (`0 < t*min(g, a*lam*N)`) (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves exact topological sector algebra and positive gap floor.
2. **Exact-Q 4-Sector `Z_2 × Z_2` Group & Gap Floor (`1/10 > 0`) Audit (Python `0/0/0`):** validates all 16 sector products and gap floor.
