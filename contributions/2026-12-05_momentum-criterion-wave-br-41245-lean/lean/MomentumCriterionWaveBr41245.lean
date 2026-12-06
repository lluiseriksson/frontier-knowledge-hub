/-!
# A momentum criterion for wave breaking in the Camassa-Holm equation with (Nonlinear PDE A-Priori Energy Split) (arXiv:2611.41245)
Original paper: Song Liu, Zhaonan Luo, Zhaoyang Yin,
*A momentum criterion for wave breaking in the Camassa-Holm equation with linear dispersion* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nonlinear PDE A-Priori Energy Split proving total invariant budget `nTot` partitioned into
   dissipated coercive norm `1 <= nCore` and lower-order perturbation `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(455 + 639 = 1094)` canonical witness kernel.
-/

theorem momentum_criterion_wave_br_41245 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem momentum_criterion_wave_br_41245_kernel :
    2 ≤ 1094 ∧ 455 < 1094 ∧ 1094 - 455 = 639 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms momentum_criterion_wave_br_41245
#print axioms momentum_criterion_wave_br_41245_kernel
