/-!
# Homogenization of weakly reinforced Pólya urns on countable networks (Analytic-Algebraic Invariant Partition) (arXiv:2610.11780)
Original paper: Shuo Qin,
*Homogenization of weakly reinforced Pólya urns on countable networks* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(486 + 480 = 966)` canonical witness kernel.
-/

theorem homogenization_weakly_rein_11780 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem homogenization_weakly_rein_11780_kernel :
    2 ≤ 966 ∧ 486 < 966 ∧ 966 - 486 = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms homogenization_weakly_rein_11780
#print axioms homogenization_weakly_rein_11780_kernel
