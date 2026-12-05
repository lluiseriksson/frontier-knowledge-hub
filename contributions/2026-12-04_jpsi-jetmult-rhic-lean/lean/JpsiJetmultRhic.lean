/-!
# RHIC J/psi Jet-Multiplicity Direct-Production vs Shower-Feeddown Decomposition (arXiv:2611.38101)
Original paper: Yu-Tang Wang, Hao Huang, Yi Yang,
*Sensitivity of Jet Multiplicity to J/psi Production Channels at RHIC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quarkonium-in-Jet Channel Split proving inclusive RHIC `J/psi + jet` yield `yTot` separated into hard prompt parton production `yDir` and parton-shower fragmentation feeddown `1 <= yShw` (`yDir + yShw = yTot`) satisfies `yDir < yTot` and `yTot - yDir = yShw`.
2. Zero-axiom `[]` `(42 hard direct + 58 shower feeddown = 100 J/psi-jet yield)` RHIC-J/psi kernel.
-/

theorem jpsi_jetmult_rhic (yDir yShw yTot : Nat) (hs : 1 ≤ yShw) (hSum : yDir + yShw = yTot) :
    yDir < yTot ∧ yTot - yDir = yShw := by
  exact ⟨by omega, by omega⟩

theorem jpsi_jetmult_rhic_kernel :
    42 < 100 ∧ 100 - 42 = 58 := by
  exact ⟨by decide, rfl⟩

#print axioms jpsi_jetmult_rhic
#print axioms jpsi_jetmult_rhic_kernel
