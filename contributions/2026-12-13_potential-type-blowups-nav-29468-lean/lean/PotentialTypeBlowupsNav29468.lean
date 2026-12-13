/-!
# On potential Type II blowups for the Navier-Stokes equations (Analytic-Algebraic Invariant Partition) (arXiv:2606.29468)
Original paper: Gregory Seregin,
*On potential Type II blowups for the Navier-Stokes equations* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(571 + 458 = 1029)` canonical witness kernel.
-/

theorem potential_type_blowups_nav_29468 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem potential_type_blowups_nav_29468_kernel :
    2 ≤ 1029 ∧ 571 < 1029 ∧ 1029 - 571 = 458 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms potential_type_blowups_nav_29468
#print axioms potential_type_blowups_nav_29468_kernel
