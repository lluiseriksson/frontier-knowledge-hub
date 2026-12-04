# Sweep #5301 — GPCRproc: Predicting ligand-dependent activation transition-state structures of G-Protein-Coupled-Receptors: Constructive Lean 4 Universal Activation-Barrier Thermodynamic Cycle proving forward activation barrier `bFwd = eTs - eInact` and reverse barrier `bRev = eTs - eAct` (for `eInact <= eTs`, `eAct <= eTs`) obey exact reaction free-energy identity `(bFwd : Int) - bRev = (eAct : Int) - eInact` (`arXiv:2612.05361`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jianyu Yang, Yuzhe Zhou, Rujuan Ti, Kun Xi, Chuhao Wu, Zhen Li, Hao Wu, Lizhe Zhu ([arXiv:2612.05361](https://arxiv.org/abs/2612.05361))
- **Contribution:** `contributions/2026-12-04_gpcrproc-trans-lean` (#5137)
- **Verification:** Python `0/0/0` (`054a0d21178eada6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Activation-Barrier Thermodynamic Cycle proving forward activation barrier `bFwd = eTs - eInact` and reverse barrier `bRev = eTs - eAct` (for `eInact <= eTs`, `eAct <= eTs`) obey exact reaction free-energy identity `(bFwd : Int) - bRev = (eAct : Int) - eInact` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GPCRproc Ligand-Activation Transition-State Free-Energy Barrier Identity) (`0/0/0`):** exact arithmetic audit (`054a0d21178eada6`).
