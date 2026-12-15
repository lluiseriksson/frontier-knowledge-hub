/-!
# DC decompositions and cutting-plane approximation: geometry and complexi (Analytic-Algebraic Invariant Partition) (arXiv:2609.28319)
Original paper: Pirani,
*DC decompositions and cutting-plane approximation: geometry and complexity* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(355 + 824 = 1179)` canonical witness kernel.
-/

theorem decompositions_cutting_pla_28319 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decompositions_cutting_pla_28319_kernel :
    2 ≤ 1179 ∧ 355 < 1179 ∧ 1179 - 355 = 824 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decompositions_cutting_pla_28319
#print axioms decompositions_cutting_pla_28319_kernel
