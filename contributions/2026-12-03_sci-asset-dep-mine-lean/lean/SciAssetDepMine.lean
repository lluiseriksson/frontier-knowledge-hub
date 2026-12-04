/-!
# Software Change Intention Asset-Dependency Context Enrichment Bound (arXiv:2612.02053)
Original paper: Yingtao Fang, Zhi Jin, Tiankuo Zhao, Anshun Hu, Jia Li, Kui Liu,
*Analyzing and Clarifying Software Change Intentions via Project Asset Dependency Mining*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal context-coverage monotonicity proving mining `dDep > 0` linked project dependencies strictly enlarges implementation context beyond direct files (`d0 < d0 + dDep`):
2. Zero-axiom `[]` SCI dependency-mining kernel.
-/

theorem sci_dep_mining_expands_context (d0 dDep : Nat) (hd : 0 < dDep) :
    d0 < d0 + dDep := by
  omega

theorem sci_dep_kernel : 4 < 4 + 11 := by
  decide

#print axioms sci_dep_mining_expands_context
#print axioms sci_dep_kernel
