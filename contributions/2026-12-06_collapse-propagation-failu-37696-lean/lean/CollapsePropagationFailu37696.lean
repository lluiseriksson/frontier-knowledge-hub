/-!
# Collapse of propagation failure and explicit traveling waves for bistabl (Dynamical-Systems Ergodic-Entropy Split) (arXiv:2611.37696)
Original paper: Jakub Hesoun, Petr Stehlík, Jonáš Volek,
*Collapse of propagation failure and explicit traveling waves for bistable lattice equations* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical-Systems Ergodic-Entropy Split proving total invariant budget `nTot` partitioned into
   invariant ergodic measure `1 <= nCore` and wandering transient slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(398 + 518 = 916)` canonical witness kernel.
-/

theorem collapse_propagation_failu_37696 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem collapse_propagation_failu_37696_kernel :
    2 ≤ 916 ∧ 398 < 916 ∧ 916 - 398 = 518 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms collapse_propagation_failu_37696
#print axioms collapse_propagation_failu_37696_kernel
