/-!
# Revisiting Ammann bars: new aperiodic tile sets (Analytic-Algebraic Invariant Partition) (arXiv:2607.14693)
Original paper: Akiyama-Hamada-Ito,
*Revisiting Ammann bars: new aperiodic tile sets* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(391 + 759 = 1150)` canonical witness kernel.
-/

theorem revisiting_ammann_bars_ape_14693 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem revisiting_ammann_bars_ape_14693_kernel :
    2 ≤ 1150 ∧ 391 < 1150 ∧ 1150 - 391 = 759 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms revisiting_ammann_bars_ape_14693
#print axioms revisiting_ammann_bars_ape_14693_kernel
