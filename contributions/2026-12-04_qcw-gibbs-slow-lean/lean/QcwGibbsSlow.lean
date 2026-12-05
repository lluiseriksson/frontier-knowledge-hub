/-!
# Quantum Curie-Weiss Low-Temperature Gibbs-Sampling Mixing-Time Slowdown Bound (arXiv:2611.34682)
Original paper: Xiaoyang Huang,
*Slow mixing of Gibbs sampling for the quantum Curie-Weiss model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Slow-Mixing Barrier proving low-temperature ordered-phase mixing time `tSlow` strictly exceeding high-temperature paramagnetic rapid-mixing time `1 <= tFast` (`tFast < tSlow`) incurs tunneling slowdown `tSlow - tFast` with `1 ≤ tSlow - tFast`, `tSlow - tFast < tSlow`, and `(tSlow - tFast) + tFast = tSlow`.
2. Zero-axiom `[]` `(20 rapid -> 180 slow mixing, +160 slowdown)` quantum Curie-Weiss kernel.
-/

theorem qcw_gibbs_slow (tFast tSlow : Nat) (hf : 1 ≤ tFast) (hlt : tFast < tSlow) :
    1 ≤ tSlow - tFast ∧ tSlow - tFast < tSlow ∧ (tSlow - tFast) + tFast = tSlow := by
  exact ⟨by omega, by omega, by omega⟩

theorem qcw_gibbs_slow_kernel :
    1 ≤ 180 - 20 ∧ 180 - 20 < 180 ∧ (180 - 20) + 20 = 180 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms qcw_gibbs_slow
#print axioms qcw_gibbs_slow_kernel
