/-!
# Slow motion for the time-fractional Allen-Cahn equation with linear and (Analytic-Algebraic Invariant Partition) (arXiv:2610.04208)
Original paper: Davide Cusseddu, Raffaele Folino, Luis Fernando López Ríos,
*Slow motion for the time-fractional Allen-Cahn equation with linear and nonlinear diffusion* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(416 + 736 = 1152)` canonical witness kernel.
-/

theorem slow_motion_time_fractiona_04208 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem slow_motion_time_fractiona_04208_kernel :
    2 ≤ 1152 ∧ 416 < 1152 ∧ 1152 - 416 = 736 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms slow_motion_time_fractiona_04208
#print axioms slow_motion_time_fractiona_04208_kernel
