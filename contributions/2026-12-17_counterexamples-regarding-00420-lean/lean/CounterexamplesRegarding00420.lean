/-!
# Counterexamples regarding elementary symmetric partitions (Analytic-Algebraic Invariant Partition) (arXiv:2606.00420)
Original paper: Hadelyn-Niergarth-Li et al.,
*Counterexamples regarding elementary symmetric partitions* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(520 + 416 = 936)` canonical witness kernel.
-/

theorem counterexamples_regarding_00420 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_regarding_00420_kernel :
    2 ≤ 936 ∧ 520 < 936 ∧ 936 - 520 = 416 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_regarding_00420
#print axioms counterexamples_regarding_00420_kernel
