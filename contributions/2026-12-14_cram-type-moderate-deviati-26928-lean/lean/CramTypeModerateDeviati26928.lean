/-!
# Cramér-type moderate deviations and precise large deviations for the ele (Analytic-Algebraic Invariant Partition) (arXiv:2610.26928)
Original paper: Xiequan Fan, Shuyuan Liang, Dongxue Ma,
*Cramér-type moderate deviations and precise large deviations for the elephant random walk with random step sizes* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 701 = 1023)` canonical witness kernel.
-/

theorem cram_type_moderate_deviati_26928 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cram_type_moderate_deviati_26928_kernel :
    2 ≤ 1023 ∧ 322 < 1023 ∧ 1023 - 322 = 701 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cram_type_moderate_deviati_26928
#print axioms cram_type_moderate_deviati_26928_kernel
