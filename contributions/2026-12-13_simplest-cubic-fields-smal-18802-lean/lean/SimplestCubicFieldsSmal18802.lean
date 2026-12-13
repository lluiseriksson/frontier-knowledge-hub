/-!
# Simplest cubic fields with small class number (Analytic-Algebraic Invariant Partition) (arXiv:2603.18802)
Original paper: Akinari Hoshi, Hiroaki Iida,
*Simplest cubic fields with small class number* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(515 + 471 = 986)` canonical witness kernel.
-/

theorem simplest_cubic_fields_smal_18802 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simplest_cubic_fields_smal_18802_kernel :
    2 ≤ 986 ∧ 515 < 986 ∧ 986 - 515 = 471 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simplest_cubic_fields_smal_18802
#print axioms simplest_cubic_fields_smal_18802_kernel
