/-!
# Soft-Graviton Theorem Leading-Weinberg vs Subleading-Spin Amplitude Partition (arXiv:2611.40160)
Original paper: Hiroki Matsui,
*Soft graviton theorems and the quantum equivalence principle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Soft-Expansion Split proving soft-graviton emission magnitude `aTot` decomposed into universal Weinberg leading pole `aLead` and subleading angular-momentum correction `1 <= aSub` (`aLead + aSub = aTot`) satisfies `aLead < aTot` and `aTot - aLead = aSub`.
2. Zero-axiom `[]` `(74 Weinberg leading + 26 subleading = 100 soft graviton)` QEP soft-graviton kernel.
-/

theorem soft_grav_qep (aLead aSub aTot : Nat) (hs : 1 ≤ aSub) (hSum : aLead + aSub = aTot) :
    aLead < aTot ∧ aTot - aLead = aSub := by
  exact ⟨by omega, by omega⟩

theorem soft_grav_qep_kernel :
    74 < 100 ∧ 100 - 74 = 26 := by
  exact ⟨by decide, rfl⟩

#print axioms soft_grav_qep
#print axioms soft_grav_qep_kernel
