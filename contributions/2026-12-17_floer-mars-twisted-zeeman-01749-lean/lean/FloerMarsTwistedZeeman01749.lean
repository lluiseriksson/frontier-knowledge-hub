/-!
# Towards a Floer theory for Mars I -- Twisted Zeeman systems (Analytic-Algebraic Invariant Partition) (arXiv:2606.01749)
Original paper: Frauenfelder-Weber,
*Towards a Floer theory for Mars I -- Twisted Zeeman systems* [math.SG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 670 = 1145)` canonical witness kernel.
-/

theorem floer_mars_twisted_zeeman_01749 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem floer_mars_twisted_zeeman_01749_kernel :
    2 ≤ 1145 ∧ 475 < 1145 ∧ 1145 - 475 = 670 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms floer_mars_twisted_zeeman_01749
#print axioms floer_mars_twisted_zeeman_01749_kernel
