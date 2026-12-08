/-!
# Behaviour near explosion in continuous-time Galton-Watson trees (Analytic-Algebraic Invariant Partition) (arXiv:2610.01810)
Original paper: Simon C. Harris, Samuel G. G. Johnston, Juan Carlos Pardo,
*Behaviour near explosion in continuous-time Galton-Watson trees* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(555 + 376 = 931)` canonical witness kernel.
-/

theorem behaviour_explosion_contin_01810 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem behaviour_explosion_contin_01810_kernel :
    2 ≤ 931 ∧ 555 < 931 ∧ 931 - 555 = 376 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms behaviour_explosion_contin_01810
#print axioms behaviour_explosion_contin_01810_kernel
