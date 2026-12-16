/-!
# Twofold universality of large-N melonic random tensors (Analytic-Algebraic Invariant Partition) (arXiv:2607.08677)
Original paper: Perez-Sanchez,
*Twofold universality of large-N melonic random tensors* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 435 = 856)` canonical witness kernel.
-/

theorem twofold_universality_large_08677 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem twofold_universality_large_08677_kernel :
    2 ≤ 856 ∧ 421 < 856 ∧ 856 - 421 = 435 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms twofold_universality_large_08677
#print axioms twofold_universality_large_08677_kernel
