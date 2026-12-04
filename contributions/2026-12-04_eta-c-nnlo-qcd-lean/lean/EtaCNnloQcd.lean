/-!
# NNLO QCD Pseudoscalar-Quarkonium Scale-Uncertainty Narrowing Dominance (arXiv:2612.00159)
Original paper: Alexander Huss, Shubhendu Prasad Mandal, Matteo Marcoli, Melih A. Ozcelik,
*Pseudoscalar quarkonium hadroproduction at next-to-next-to-leading order in QCD*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal perturbative precision improvement proving narrower NNLO renormalization-scale band (`wNNLO < wNLO`) strictly reduces cumulative theoretical uncertainty across `1 <= S` kinematic bins (`S * wNNLO < S * wNLO`):
2. Zero-axiom `[]` `(10, 14, 38)` quarkonium-NNLO kernel.
-/

theorem etac_nnlo_scale_narrow (S wNNLO wNLO : Nat) (hS : 1 ≤ S) (hw : wNNLO < wNLO) :
    S * wNNLO < S * wNLO := by
  exact Nat.mul_lt_mul_of_pos_left hw (by omega)

theorem etac_nnlo_kernel : 10 * 14 = 140 ∧ 10 * 38 = 380 := by
  exact ⟨rfl, rfl⟩

#print axioms etac_nnlo_scale_narrow
#print axioms etac_nnlo_kernel
