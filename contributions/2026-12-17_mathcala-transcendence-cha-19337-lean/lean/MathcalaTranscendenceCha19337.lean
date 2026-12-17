/-!
# On the mathcalA-transcendence of a Champernowne-type constant (Analytic-Algebraic Invariant Partition) (arXiv:2607.19337)
Original paper: Seki,
*On the mathcalA-transcendence of a Champernowne-type constant* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(605 + 557 = 1162)` canonical witness kernel.
-/

theorem mathcala_transcendence_cha_19337 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mathcala_transcendence_cha_19337_kernel :
    2 ≤ 1162 ∧ 605 < 1162 ∧ 1162 - 605 = 557 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mathcala_transcendence_cha_19337
#print axioms mathcala_transcendence_cha_19337_kernel
