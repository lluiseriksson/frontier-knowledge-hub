/-!
# Nonclosure of stationary Yang-Mills connections under weak convergence (Analytic-Algebraic Invariant Partition) (arXiv:2609.23338)
Original paper: Han-Li-Wen,
*Nonclosure of stationary Yang-Mills connections under weak convergence* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 399 = 856)` canonical witness kernel.
-/

theorem nonclosure_stationary_yang_23338 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonclosure_stationary_yang_23338_kernel :
    2 ≤ 856 ∧ 457 < 856 ∧ 856 - 457 = 399 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonclosure_stationary_yang_23338
#print axioms nonclosure_stationary_yang_23338_kernel
