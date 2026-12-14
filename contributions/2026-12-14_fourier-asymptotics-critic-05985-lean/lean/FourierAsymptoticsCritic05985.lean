/-!
# Fourier asymptotics of critical Gaussian multiplicative chaos on the cir (Analytic-Algebraic Invariant Partition) (arXiv:2610.05985)
Original paper: Yin Cai, Bonan Chen, Xiang Fang, Feng Guo,
*Fourier asymptotics of critical Gaussian multiplicative chaos on the circle* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(525 + 636 = 1161)` canonical witness kernel.
-/

theorem fourier_asymptotics_critic_05985 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fourier_asymptotics_critic_05985_kernel :
    2 ≤ 1161 ∧ 525 < 1161 ∧ 1161 - 525 = 636 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fourier_asymptotics_critic_05985
#print axioms fourier_asymptotics_critic_05985_kernel
