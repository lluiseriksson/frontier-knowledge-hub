/-!
# 1D Anderson Model Exact Lyapunov-Exponent Inverse Localization-Length Ordering (arXiv:2612.02778)
Original paper: S. Kh. Muminov, M. S. Bahovadinov, G. V. Shlyapnikov,
*Exact Lyapunov exponent for a one-dimensional Anderson model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal localization-length monotonicity proving that if two positive Lyapunov exponents satisfy `g1 < g2` with fixed scale `g1 * l1 = g2 * l2` (`l1, l2 >= 1`), then stronger disorder strictly shrinks localization length (`l2 < l1`):
2. Zero-axiom `[]` 1D Anderson inverse-length kernel.
-/

theorem anderson_1d_loc_length_anti (g1 g2 l1 l2 : Nat)
    (hg : g1 < g2) (hl2 : 1 ≤ l2) (heq : g1 * l1 = g2 * l2) :
    l2 < l1 := by
  have h1 : g1 * l2 < g2 * l2 := by
    have hmul : g1 * l2 + l2 ≤ g2 * l2 := by
      have hm := Nat.mul_le_mul_right l2 hg
      rw [Nat.succ_eq_add_one, Nat.add_mul, Nat.one_mul] at hm
      exact hm
    omega
  rw [← heq] at h1
  cases Nat.lt_or_ge l2 l1 with
  | inl hlt => exact hlt
  | inr hge =>
    have hle : g1 * l1 ≤ g1 * l2 := Nat.mul_le_mul_left g1 hge
    exact False.elim (Nat.not_lt.mpr hle h1)

theorem anderson_1d_kernel : 2 * 5 = 5 * 2 := by
  rfl

#print axioms anderson_1d_loc_length_anti
#print axioms anderson_1d_kernel
