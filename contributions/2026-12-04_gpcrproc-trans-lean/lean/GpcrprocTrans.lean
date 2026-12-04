/-!
# GPCRproc Ligand-Activation Transition-State Free-Energy Barrier Identity (arXiv:2612.05361)
Original paper: Jianyu Yang, Yuzhe Zhou, Rujuan Ti, Kun Xi, Chuhao Wu, Zhen Li, Hao Wu, Lizhe Zhu,
*GPCRproc: Predicting ligand-dependent activation transition-state structures of G-Protein-Coupled-Receptors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Activation-Barrier Thermodynamic Cycle proving forward activation barrier `bFwd = eTs - eInact` and reverse barrier `bRev = eTs - eAct` (for `eInact <= eTs`, `eAct <= eTs`) obey exact reaction free-energy identity `(bFwd : Int) - bRev = (eAct : Int) - eInact`:
2. Zero-axiom `[]` `(eInact = 20, eAct = 25, eTs = 55)` GPCR activation-barrier kernel.
-/

theorem gpcrproc_trans (eInact eAct eTs : Nat)
    (h1 : eInact ≤ eTs) (h2 : eAct ≤ eTs) :
    ((eTs - eInact : Nat) : Int) - ((eTs - eAct : Nat) : Int) = (eAct : Int) - (eInact : Int) := by
  omega

theorem gpcrproc_kernel :
    ((55 - 20 : Nat) : Int) - ((55 - 25 : Nat) : Int) = (25 : Int) - 20 := by
  rfl

#print axioms gpcrproc_trans
#print axioms gpcrproc_kernel
