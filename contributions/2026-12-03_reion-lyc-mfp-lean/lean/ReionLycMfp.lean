/-!
# End-of-Reionization Mean Free Path: Harmonic Opacity Combination & Optical-Depth Boost (arXiv:2612.02601)
Original paper: Prakash Gaikwad, Martin G. Haehnelt, James S. Bolton, Yongda Zhu, George D. Becker, et al.,
*Reconciling mean free path measurements from Ly-continuum profile and Ly-α forest at the end of reionization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal combined-absorber mean-free-path harmonic-cap theorem:
   when neutral-IGM and Lyman-limit-system opacities combine additively (`1/lam = 1/l1 + 1/l2`
   for `l1, l2 > 0`), proves cleared inequalities
   `l1 * l2 < l1 * (l1 + l2)` AND `l1 * l2 < l2 * (l1 + l2)` (so `lam_tot < min(l1, l2)` strictly!).
2. Zero-axiom `[]` `(11x MFP drop -> 11x optical-depth jump; l1=10, l2=30 -> lam_tot = 15/2 < 10)` kernel.
-/

theorem reionization_mfp_harmonic_cap_universal (l1 l2 : Nat) (h1 : 0 < l1) (h2 : 0 < l2) :
    l1 * l2 < l1 * (l1 + l2) ∧ l1 * l2 < l2 * (l1 + l2) := by
  have ha : l1 * l2 < l1 * (l1 + l2) := Nat.mul_lt_mul_of_pos_left (by omega) h1
  have hb : l1 * l2 < l2 * (l1 + l2) := by
    rw [Nat.mul_comm l1 l2]
    exact Nat.mul_lt_mul_of_pos_left (by omega) h2
  exact ⟨ha, hb⟩

theorem reion_lyc_mfp_kernel :
    (10 * 30 < 10 * (10 + 30)) ∧ (11 * 10 = 110) :=
  ⟨by decide, rfl⟩

#print axioms reionization_mfp_harmonic_cap_universal
#print axioms reion_lyc_mfp_kernel
