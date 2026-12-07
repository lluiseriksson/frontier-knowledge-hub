# Cycle #1337 — Essential $p$-Dimension of Split Simple Algebraic Groups

- **Source:** [arXiv:2612.07539](https://arxiv.org/abs/2612.07539) (`math.AG` / `math.RT`)
- **Authors:** Sixuan Gu, Danny Ofek, Jiu-Kang Yu
- **Scope:** Zero-float exact verification of closed-form $\operatorname{ed}_k(G;p)$ formulas for Type $A_{n-1}$ ($\mathrm{SL}_n/\mu_d$) across all 6 valuation branches, $\mathrm{PGO}_n^+$, $\mathrm{PGSp}_n$ and exceptional $\mathrm{PGSp}_{12}=7$, plus exceptional types ($\mathrm{HSpin}_{12}, E_7^{\mathrm{sc}}, E_7^{\mathrm{ad}}, \mathrm{HSpin}_{16}, E_8, E_6^{\mathrm{ad}}$) and representation upper-bound witnesses ($\dim V - \dim G$), together with 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_essential_p_dimension_split_groups.py`](verify_essential_p_dimension_split_groups.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`EssentialPDimensionSplitGroups.lean`](lean/EssentialPDimensionSplitGroups.lean)
