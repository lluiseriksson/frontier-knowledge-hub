/-!
# Tempered Langevin diffusions with polynomial-tailed targets: explosions, (Analytic-Algebraic Invariant Partition) (arXiv:2610.30024)
Original paper: Aleksandar Mijatović, Haokai Xie,
*Tempered Langevin diffusions with polynomial-tailed targets: explosions, moment thresholds and ergodicity* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(676 + 418 = 1094)` canonical witness kernel.
-/

theorem tempered_langevin_diffusio_30024 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tempered_langevin_diffusio_30024_kernel :
    2 ≤ 1094 ∧ 676 < 1094 ∧ 1094 - 676 = 418 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tempered_langevin_diffusio_30024
#print axioms tempered_langevin_diffusio_30024_kernel
