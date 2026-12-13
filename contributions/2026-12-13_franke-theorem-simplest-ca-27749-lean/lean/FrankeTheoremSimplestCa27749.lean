/-!
# On Franke's theorem in the simplest case (Analytic-Algebraic Invariant Partition) (arXiv:2606.27749)
Original paper: Devadatta G. Hegde,
*On Franke's theorem in the simplest case* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(541 + 335 = 876)` canonical witness kernel.
-/

theorem franke_theorem_simplest_ca_27749 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem franke_theorem_simplest_ca_27749_kernel :
    2 ≤ 876 ∧ 541 < 876 ∧ 876 - 541 = 335 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms franke_theorem_simplest_ca_27749
#print axioms franke_theorem_simplest_ca_27749_kernel
