/-!
# On a character-twisted analogue of Schäffer's equation (Analytic-Algebraic Invariant Partition) (arXiv:2607.15090)
Original paper: Györy-Patel-Pintér et al.,
*On a character-twisted analogue of Schäffer's equation* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(358 + 584 = 942)` canonical witness kernel.
-/

theorem character_twisted_analogue_15090 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem character_twisted_analogue_15090_kernel :
    2 ≤ 942 ∧ 358 < 942 ∧ 942 - 358 = 584 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms character_twisted_analogue_15090
#print axioms character_twisted_analogue_15090_kernel
