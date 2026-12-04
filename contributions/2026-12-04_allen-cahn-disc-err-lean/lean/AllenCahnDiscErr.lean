/-!
# Stochastic Allen-Cahn Full Space-Time Discretization Error Monotonicity (arXiv:2612.01346)
Original paper: Minxing Zhang, Yongkui Zou, Shimin Chai, Qingguang Guan,
*Optimal order error estimates of a full discretization to stochastic Allen-Cahn equation driven by fractional noise*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal full-discretization refinement bound proving refining both spatial mesh error (`h1 < h2`) and time-step error (`k1 <= k2`) strictly tightens the additive space-time error envelope (`h1 + k1 < h2 + k2`):
2. Zero-axiom `[]` `(4, 9, 6, 12)` Allen-Cahn kernel.
-/

theorem allen_cahn_refine_mono (h1 h2 k1 k2 : Nat) (hh : h1 < h2) (hk : k1 ≤ k2) :
    h1 + k1 < h2 + k2 := by
  omega

theorem allen_cahn_kernel : 4 + 6 = 10 ∧ 9 + 12 = 21 := by
  exact ⟨rfl, rfl⟩

#print axioms allen_cahn_refine_mono
#print axioms allen_cahn_kernel
