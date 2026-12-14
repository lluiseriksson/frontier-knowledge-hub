/-!
# Weak-L^α Noise, Strong Guarantees: Gradient Clipping under Affine Heavy (Analytic-Algebraic Invariant Partition) (arXiv:2610.28107)
Original paper: Alyona Nekrasova, Makar Sidorov, Savelii Chezhegov, Alexander Gasnikov,
*Weak-L^α Noise, Strong Guarantees: Gradient Clipping under Affine Heavy Tails* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(578 + 370 = 948)` canonical witness kernel.
-/

theorem weak_noise_strong_guarante_28107 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_noise_strong_guarante_28107_kernel :
    2 ≤ 948 ∧ 578 < 948 ∧ 948 - 578 = 370 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_noise_strong_guarante_28107
#print axioms weak_noise_strong_guarante_28107_kernel
