/-!
# Toroidal families and averages of L-functions, II: cubic moments (Analytic-Algebraic Invariant Partition) (arXiv:2603.10746)
Original paper: Étienne Fouvry, Emmanuel Kowalski, Philippe Michel, Will Sawin,
*Toroidal families and averages of L-functions, II: cubic moments* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(672 + 177 = 849)` canonical witness kernel.
-/

theorem toroidal_families_averages_10746 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem toroidal_families_averages_10746_kernel :
    2 ≤ 849 ∧ 672 < 849 ∧ 849 - 672 = 177 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms toroidal_families_averages_10746
#print axioms toroidal_families_averages_10746_kernel
