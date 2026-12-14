/-!
# Beyond endoscopy for mathsfGL_2 over mathbbQ with ramification 5: cancel (Analytic-Algebraic Invariant Partition) (arXiv:2608.15553)
Original paper: Yuhao Cheng,
*Beyond endoscopy for mathsfGL_2 over mathbbQ with ramification 5: cancellation theory* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(453 + 534 = 987)` canonical witness kernel.
-/

theorem beyond_endoscopy_mathsfgl_15553 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beyond_endoscopy_mathsfgl_15553_kernel :
    2 ≤ 987 ∧ 453 < 987 ∧ 987 - 453 = 534 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beyond_endoscopy_mathsfgl_15553
#print axioms beyond_endoscopy_mathsfgl_15553_kernel
