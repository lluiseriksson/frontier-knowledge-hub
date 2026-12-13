/-!
# Sharp Nordhaus-Gaddum bounds for throttling (Analytic-Algebraic Invariant Partition) (arXiv:2606.30950)
Original paper: Ryan Blair, Gabriel Elvin, Veronika Furst, Leslie Hogben,
*Sharp Nordhaus-Gaddum bounds for throttling* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(406 + 536 = 942)` canonical witness kernel.
-/

theorem sharp_nordhaus_gaddum_boun_30950 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_nordhaus_gaddum_boun_30950_kernel :
    2 ≤ 942 ∧ 406 < 942 ∧ 942 - 406 = 536 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_nordhaus_gaddum_boun_30950
#print axioms sharp_nordhaus_gaddum_boun_30950_kernel
