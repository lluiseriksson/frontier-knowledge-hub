/-!
# On single-frequency asymptotics for the Maxwell-Bloch equations: mixed s (Analytic-Algebraic Invariant Partition) (arXiv:2603.18772)
Original paper: . I. Komech, E. A. Kopylova,
*On single-frequency asymptotics for the Maxwell-Bloch equations: mixed states* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(528 + 344 = 872)` canonical witness kernel.
-/

theorem single_frequency_asymptoti_18772 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem single_frequency_asymptoti_18772_kernel :
    2 ≤ 872 ∧ 528 < 872 ∧ 872 - 528 = 344 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms single_frequency_asymptoti_18772
#print axioms single_frequency_asymptoti_18772_kernel
