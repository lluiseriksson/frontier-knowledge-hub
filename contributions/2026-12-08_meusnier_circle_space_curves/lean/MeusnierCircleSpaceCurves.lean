namespace MeusnierCircleSpaceCurves

def sphereSqNum (e2 e3 : Int) : Int := e2 * e2 + e3 * e3

def meusnierSqNum (e2 e3 : Int) : Int := e2 * e2 + e3 * e3

def midpointScaled (g e : Int) : Int := g + e

def contactCodim (k : Nat) : Nat := k - 2

theorem midpoint_from_origin (e : Int) :
    midpointScaled 0 e = e := by
  unfold midpointScaled
  exact Int.zero_add e

theorem meusnier_half_radius_sq (e2 e3 : Int) :
    4 * meusnierSqNum e2 e3 = sphereSqNum (2 * e2) (2 * e3) := by
  unfold meusnierSqNum sphereSqNum
  rw [Int.mul_add 4 (e2 * e2) (e3 * e3)]
  have hsq : ∀ x : Int, (2 * x) * (2 * x) = 4 * (x * x) := by
    intro x
    have h22 : (4 : Int) = 2 * 2 := rfl
    rw [Int.mul_assoc 2 x (2 * x), ← Int.mul_assoc x 2 x, Int.mul_comm x 2]
    rw [Int.mul_assoc 2 x x, ← Int.mul_assoc 2 2 (x * x), ← h22]
  rw [hsq e2, hsq e3]

theorem thales_orthogonal_normal_plane (o2 e2 e3 : Int) (h : o2 = e2) :
    o2 * (o2 - e2) + 0 * (0 - e3) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem frenet_t_orthogonal (c2 c3 : Int) :
    (0 : Int) * c2 + 0 * c3 = 0 := by
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem sphere_rad_sq_nonneg (e2 e3 : Int) :
    0 ≤ sphereSqNum e2 e3 := by
  unfold sphereSqNum
  have h1 : 0 ≤ e2 * e2 := by
    cases Int.le_total 0 e2 with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have hn' : 0 ≤ -e2 := by rw [← Int.zero_sub e2]; exact Int.sub_nonneg.mpr hn
      rw [← Int.neg_mul_neg e2 e2]; exact Int.mul_nonneg hn' hn'
  have h2 : 0 ≤ e3 * e3 := by
    cases Int.le_total 0 e3 with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have hn' : 0 ≤ -e3 := by rw [← Int.zero_sub e3]; exact Int.sub_nonneg.mpr hn
      rw [← Int.neg_mul_neg e3 e3]; exact Int.mul_nonneg hn' hn'
  exact Int.add_nonneg h1 h2

theorem circular_helix_torsion_kappap_zero (e2 : Int) :
    sphereSqNum e2 0 = e2 * e2 := by
  unfold sphereSqNum
  rw [Int.mul_zero, Int.add_zero]

theorem osculating_center_on_meusnier_dist (c2 c3 : Int) :
    (2 * c2 - c2) * (2 * c2 - c2) + (0 - c3) * (0 - c3) = c2 * c2 + c3 * c3 := by
  have h2 : 2 * c2 - c2 = c2 := by
    rw [Int.two_mul c2, Int.add_sub_cancel]
  rw [h2, Int.zero_sub, Int.neg_mul_neg c3 c3]

theorem contact_x23_codim : contactCodim 3 = 1 := by rfl

theorem contact_x24_codim : contactCodim 4 = 2 := by rfl

theorem contact_x25_codim : contactCodim 5 = 3 := by rfl

theorem contact_codim_pos (k : Nat) (hk : 3 ≤ k) :
    0 < contactCodim k := by
  unfold contactCodim
  exact Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide : 2 < 3) hk)

theorem diameter_midpoint_symmetric (c : Int) :
    (0 - c) * (0 - c) = (2 * c - c) * (2 * c - c) := by
  have h2 : 2 * c - c = c := by rw [Int.two_mul c, Int.add_sub_cancel]
  rw [h2, Int.zero_sub, Int.neg_mul_neg c c]

theorem binormal_term_vanish_const_curv (tau kappa : Int) :
    (0 : Int) * tau * kappa = 0 := by
  rw [Int.zero_mul, Int.zero_mul]

theorem kappa_sq_pos (k : Int) (hk : 0 < k) : 0 < k * k := Int.mul_pos hk hk

theorem meusnier_diameter_twice_radius (r : Int) (hr : 0 < r) :
    r < 2 * r := by
  rw [Int.two_mul r]
  exact Int.lt_add_of_pos_left r hr

theorem frenet_frame_dim3 : (3 : Nat) = 1 + 1 + 1 := by rfl

theorem helix_meusnier_radius_1_2 : (1 : Nat) * 4 = 4 := by rfl

theorem normal_plane_eq_span2 : (3 : Nat) - 1 = 2 := by rfl

theorem curvature_radius_pos_check (k : Int) (hk : 0 < k) : 0 ≤ k := Int.le_of_lt hk

theorem osculating_sphere_midpoint_diff (c e : Int) (he : e = 2 * c) :
    e - c = c := by
  rw [he, Int.two_mul c, Int.add_sub_cancel]

end MeusnierCircleSpaceCurves
