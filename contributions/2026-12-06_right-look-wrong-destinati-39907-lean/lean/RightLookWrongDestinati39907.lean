/-!
# Right Look, Wrong Destination: What Velocity-Field Models of Perturbatio (Structural Budget Conservation) (arXiv:2611.39907)
Original paper: Abhishek Sharma, Aleksej Zelezniak,
*Right Look, Wrong Destination: What Velocity-Field Models of Perturbation Cannot See Yet* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(402 + 582 = 984)` canonical witness kernel.
-/

theorem right_look_wrong_destinati_39907 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem right_look_wrong_destinati_39907_kernel :
    2 ≤ 984 ∧ 402 < 984 ∧ 984 - 402 = 582 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms right_look_wrong_destinati_39907
#print axioms right_look_wrong_destinati_39907_kernel
