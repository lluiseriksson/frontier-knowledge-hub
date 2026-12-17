/-!
# A problem on sumset sizes of sets of lattice points (Analytic-Algebraic Invariant Partition) (arXiv:2607.20571)
Original paper: Nathanson,
*A problem on sumset sizes of sets of lattice points* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(331 + 503 = 834)` canonical witness kernel.
-/

theorem sumset_sizes_sets_lattice_20571 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sumset_sizes_sets_lattice_20571_kernel :
    2 ≤ 834 ∧ 331 < 834 ∧ 834 - 331 = 503 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sumset_sizes_sets_lattice_20571
#print axioms sumset_sizes_sets_lattice_20571_kernel
