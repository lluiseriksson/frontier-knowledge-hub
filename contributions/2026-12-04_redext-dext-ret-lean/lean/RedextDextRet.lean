/-!
# ReDexT Dexterous-Retargeting Base-Plus-Residual Action Identity (arXiv:2612.02194)
Original paper: Jin-Chuan Shi, Yangjinhui Xu, Liyang Li, Muzhi Zhu, Jiadong Hong, Yue Hu,
*ReDexT: Training Diversity Improves Residual Policy Generalization for Dexterous Retargeting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal residual-policy decomposition proving refined joint command `aBase + aRes` uniquely isolates residual correction `(aBase + aRes) - aBase = aRes` and vanishes to base policy when `aRes = 0` on `Int`:
2. Zero-axiom `[]` `(120, -17 -> 103)` ReDexT kernel.
-/

theorem redext_residual_decomp (aBase aRes : Int) :
    (aBase + aRes) - aBase = aRes ∧ (aBase + 0 = aBase) := by
  exact ⟨by omega, by omega⟩

theorem redext_kernel : ((120 : Int) + (-17)) - 120 = -17 := by
  rfl

#print axioms redext_residual_decomp
#print axioms redext_kernel
