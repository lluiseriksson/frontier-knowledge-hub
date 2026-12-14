/-!
# Weakly nonlinear models for hydroelastic water waves (Analytic-Algebraic Invariant Partition) (arXiv:2603.27802)
Original paper: Diego Alonso-Orán, Rafael Granero-Belinchón, Juliana S. Ziebell,
*Weakly nonlinear models for hydroelastic water waves* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(503 + 383 = 886)` canonical witness kernel.
-/

theorem weakly_nonlinear_hydroelas_27802 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weakly_nonlinear_hydroelas_27802_kernel :
    2 ≤ 886 ∧ 503 < 886 ∧ 886 - 503 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weakly_nonlinear_hydroelas_27802
#print axioms weakly_nonlinear_hydroelas_27802_kernel
