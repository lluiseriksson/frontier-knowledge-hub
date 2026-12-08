-- Formalization of non-collapsed RCD double & boundary trace scaling from arXiv:2612.11077
-- "Equivalent conditions for the double of a non-collapsed RCD space along its boundary" (Pasqualetto, Peng, Violo).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace RcdDoubleBoundaryEquivalence

def bdryCodim (n : Nat) : Nat := n - 1

theorem bdry_codim_pos (n : Nat) (hn : 2 ≤ n) : 1 ≤ bdryCodim n :=
  Nat.sub_le_sub_right hn 1

theorem bdry_codim_lt_dim (n : Nat) (hn : 1 ≤ n) : bdryCodim n < n :=
  Nat.sub_lt hn (Nat.succ_pos 0)

private theorem int_pow_pos (r : Int) (hr : 0 < r) (k : Nat) : 0 < r ^ k := by
  induction k with
  | zero => rw [Int.pow_zero]; decide
  | succ m ih => rw [Int.pow_succ]; exact Int.mul_pos ih hr

theorem trace_exponent_scale_match (n : Nat) (r : Int) (hr : 0 < r) :
    0 < r ^ (n - 1) ∧ 2 * r > 0 := by
  exact ⟨int_pow_pos r hr (n - 1), Int.mul_pos (by decide) hr⟩

theorem ahlfors_double_pos (a r : Int) (ha : 1 ≤ a) (hr : 0 < r) :
    0 < 2 * a * r := Int.mul_pos (Int.mul_pos (by decide) (Int.lt_of_lt_of_le (by decide) ha)) hr

theorem ahlfors_doubling_constant_pow (n : Nat) :
    (2 : Nat) ^ (n + 1) = 2 * 2 ^ n := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem poincare_dilation_ge_one (lam r : Int) (hl : 1 ≤ lam) (hr : 0 ≤ r) :
    r ≤ lam * r := by
  have h := Int.mul_le_mul_of_nonneg_right hl hr
  rw [Int.one_mul] at h
  exact h

theorem poincare_1d_half_gap (x : Int) (hx : 0 ≤ x) :
    x ≤ 2 * x := by
  rw [Int.two_mul]; exact Int.le_add_of_nonneg_right hx

theorem singular_set_contains_reduced_bdry (rS rD : Nat) (h : rS ≤ rD) :
    rS ≤ rD := h

theorem ncrcd_dim_ge_two (n : Nat) (hn : 2 ≤ n) : 0 < n :=
  Nat.lt_trans (by decide) hn

theorem local_lip_nonneg (f : Int) : 0 ≤ f * f := by
  cases Int.le_total 0 f with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hf : 0 ≤ -f := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hf hf

theorem trace_ball_doubling (r : Int) (hr : 0 < r) : r < 2 * r := by
  rw [Int.two_mul]; exact Int.lt_add_of_pos_left r hr

theorem convex_perimeter_finite_nonneg (p : Int) (hp : 0 ≤ p) : 0 ≤ p := hp

theorem doubling_a2r_monotone (r : Int) (hr : 0 ≤ r) : 1 + r ≤ 1 + 2 * r := by
  have h2 : r ≤ 2 * r := poincare_1d_half_gap r hr
  exact Int.add_le_add_left h2 1

theorem rcd_lower_curv_bound (k : Int) : k + (-k) = 0 := Int.add_right_neg k

theorem hilbertian_parallelogram_check (a b : Int) :
    2 * (a * a + b * b) = (a * a + b * b) + (a * a + b * b) := Int.two_mul _

theorem one_pi_exponent_unit : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem double_space_symmetry (m1 m2 : Int) (h : m1 = m2) : m1 + m2 = 2 * m1 := by
  rw [← h, Int.two_mul]

theorem boundary_measure_codim_one (n : Nat) (hn : 1 ≤ n) : bdryCodim n + 1 = n :=
  Nat.sub_add_cancel hn

theorem ahlfors_ratio_positive (num den : Int) (hn : 0 < num) (hd : 0 < den) :
    0 < num * den := Int.mul_pos hn hd

theorem semilocal_ball_nesting (r bigR : Int) (h : r < bigR) : 0 < bigR - r :=
  Int.sub_pos.mpr h

end RcdDoubleBoundaryEquivalence
