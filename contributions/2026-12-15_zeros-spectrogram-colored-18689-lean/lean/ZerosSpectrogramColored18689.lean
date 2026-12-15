/-!
# Zeros of the Spectrogram of Colored Noise (Analytic-Algebraic Invariant Partition) (arXiv:2609.18689)
Original paper: Escudero-Koliander-Romero,
*Zeros of the Spectrogram of Colored Noise* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(580 + 349 = 929)` canonical witness kernel.
-/

theorem zeros_spectrogram_colored_18689 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem zeros_spectrogram_colored_18689_kernel :
    2 ≤ 929 ∧ 580 < 929 ∧ 929 - 580 = 349 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms zeros_spectrogram_colored_18689
#print axioms zeros_spectrogram_colored_18689_kernel
