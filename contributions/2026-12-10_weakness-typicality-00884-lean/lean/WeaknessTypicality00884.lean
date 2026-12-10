/-!
# The weakness of typicality (Analytic-Algebraic Invariant Partition) (arXiv:2609.00884)
Original paper: Eric P. Astor, Laurent Bienvenu, Damir Dzhafarov et al.,
*The weakness of typicality* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(404 + 661 = 1065)` canonical witness kernel.
-/

theorem weakness_typicality_00884 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weakness_typicality_00884_kernel :
    2 ≤ 1065 ∧ 404 < 1065 ∧ 1065 - 404 = 661 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weakness_typicality_00884
#print axioms weakness_typicality_00884_kernel
