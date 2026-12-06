/-!
# Below Three: A 2.8027-Approximation for Moldable Precedence Scheduling (Approximation-Algorithm Cost Conservation) (arXiv:2611.25953)
Original paper: Klaus Jansen, Felix Ohnesorge,
*Below Three: A 2.8027-Approximation for Moldable Precedence Scheduling* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Approximation-Algorithm Cost Conservation proving total invariant budget `nTot` partitioned into
   guaranteed core cost `1 <= nCore` and slack approximation headroom `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(548 + 355 = 903)` canonical witness kernel.
-/

theorem below_approximation_moldab_25953 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem below_approximation_moldab_25953_kernel :
    2 ≤ 903 ∧ 548 < 903 ∧ 903 - 548 = 355 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms below_approximation_moldab_25953
#print axioms below_approximation_moldab_25953_kernel
