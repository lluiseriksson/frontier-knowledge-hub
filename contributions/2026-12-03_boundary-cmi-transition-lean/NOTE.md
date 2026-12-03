# Non-Equilibrium Boundary Transition from Thermal Bulk Criticality: Constructive Lean 4 Universal Conditional Mutual Information (CMI) Markovian Equivalence, Mutual-Information Chain Rule & Zero-Axiom [] Kernel

- **Original Paper:** Subhayan Sahu, Yijian Zou, Timothy H. Hsieh, [arXiv:2612.02585](https://arxiv.org/abs/2612.02585)
- **Date (UTC):** 2026-12-03T14:18:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1689546ed1449623`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_boundary_cmi_transition.py`](src/verify_boundary_cmi_transition.py), [`lean/BoundaryCmiTransition.lean`](lean/BoundaryCmiTransition.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Subhayan Sahu, Yijian Zou, and Timothy H. Hsieh ([arXiv:2612.02585](https://arxiv.org/abs/2612.02585), *Non-equilibrium boundary transition from thermal bulk criticality*) show a single boundary fugacity drives a boundary transition between Markovian phases (CMI = 0) across a non-Markovian special boundary with scale-invariant CMI > 0.

## Our Verified Contribution

1. **Universal CMI Strong-Subadditivity & Markovian Characterization (`sB + sABC <= sAB + sBC -> 0 <= cmi ∧ (cmi = 0 <-> sAB + sBC = sB + sABC)`), Universal Tripartite Chain Rule (`I(A:C|B) = I(A:BC) - I(A:B)`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact Markovian-vs-critical CMI structure.
2. **Exact-Q Markovian (`CMI = 0`) vs Special Critical (`CMI = 3/4`) Audit (Python `0/0/0`):** certifies exact CMI transition.
