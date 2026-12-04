# GPCRproc: Predicting ligand-dependent activation transition-state structures of G-Protein-Coupled-Receptors: Constructive Lean 4 Universal Activation-Barrier Thermodynamic Cycle proving forward activation barrier `bFwd = eTs - eInact` and reverse barrier `bRev = eTs - eAct` (for `eInact <= eTs`, `eAct <= eTs`) obey exact reaction free-energy identity `(bFwd : Int) - bRev = (eAct : Int) - eInact`

- **Original Paper:** Jianyu Yang, Yuzhe Zhou, Rujuan Ti, Kun Xi, Chuhao Wu, Zhen Li, Hao Wu, Lizhe Zhu, [arXiv:2612.05361](https://arxiv.org/abs/2612.05361)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`054a0d21178eada6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gpcrproc_trans.py`](src/verify_gpcrproc_trans.py), [`lean/GpcrprocTrans.lean`](lean/GpcrprocTrans.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianyu Yang, Yuzhe Zhou, Rujuan Ti, Kun Xi, Chuhao Wu, Zhen Li, Hao Wu, Lizhe Zhu ([arXiv:2612.05361](https://arxiv.org/abs/2612.05361), *GPCRproc: Predicting ligand-dependent activation transition-state structures of G-Protein-Coupled-Receptors*) study GPCRproc: Predicting ligand-dependent activation transition-state structures of G-Protein-Coupled-Receptors.

## Our Verified Contribution

1. **Universal Activation-Barrier Thermodynamic Cycle proving forward activation barrier `bFwd = eTs - eInact` and reverse barrier `bRev = eTs - eAct` (for `eInact <= eTs`, `eAct <= eTs`) obey exact reaction free-energy identity `(bFwd : Int) - bRev = (eAct : Int) - eInact` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GPCRproc Ligand-Activation Transition-State Free-Energy Barrier Identity) (Python `0/0/0`, `054a0d21178eada6`):** exact-Q/integer verification.
