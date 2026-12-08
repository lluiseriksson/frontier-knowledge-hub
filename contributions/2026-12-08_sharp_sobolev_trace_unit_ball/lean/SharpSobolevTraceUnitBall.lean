namespace SharpSobolevTraceUnitBall

/-- Integer absolute value `|x|`. -/
def absInt (x : Int) : Int := if 0 <= x then x else -x

/-- Discrete Dirichlet-to-Neumann pair energy `(a - b)^2`. -/
def pairDiffSq (a b : Int) : Int := (a - b) * (a - b)

theorem sobolev_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem absInt_sq_eq (x : Int) : absInt x * absInt x = x * x := by
  dsimp [absInt]
  split
  · rfl
  · exact Int.neg_mul_neg x x

theorem absInt_mul_nonneg_bound (a b : Int) : a * b <= absInt a * absInt b := by
  dsimp [absInt]
  split <;> split
  · exact Int.le_refl (a * b)
  · next ha hb =>
    have hneg : b <= 0 := Int.le_of_lt (Int.not_le.mp hb)
    have h1 : a * b <= 0 := Int.mul_nonpos_of_nonneg_of_nonpos ha hneg
    have h2 : 0 <= a * (-b) := Int.mul_nonneg ha (Int.neg_nonneg.mpr hneg)
    exact Int.le_trans h1 h2
  · next ha hb =>
    have hneg : a <= 0 := Int.le_of_lt (Int.not_le.mp ha)
    have h1 : a * b <= 0 := Int.mul_nonpos_of_nonpos_of_nonneg hneg hb
    have h2 : 0 <= (-a) * b := Int.mul_nonneg (Int.neg_nonneg.mpr hneg) hb
    exact Int.le_trans h1 h2
  · next ha hb =>
    rw [Int.neg_mul_neg]
    exact Int.le_refl (a * b)

theorem dn_kato_contraction (a b : Int) :
    pairDiffSq (absInt a) (absInt b) <= pairDiffSq a b := by
  dsimp [pairDiffSq]
  have expand : forall x y : Int, (x - y) * (x - y) = (x * x + y * y) - 2 * (x * y) := by
    intro x y
    rw [Int.sub_mul x y (x - y), Int.mul_sub x x y, Int.mul_sub y x y, Int.mul_comm y x]
    rw [Int.sub_eq_add_neg (a := x * x - x * y) (b := x * y - y * y)]
    rw [Int.sub_eq_add_neg (a := x * y) (b := y * y), Int.neg_add (a := x * y) (b := -(y * y)), Int.neg_neg]
    rw [Int.sub_eq_add_neg (a := x * x) (b := x * y)]
    rw [← Int.add_assoc (x * x + -(x * y)) (-(x * y)) (y * y), Int.add_assoc (x * x) (-(x * y)) (-(x * y))]
    have h2n : -(x * y) + -(x * y) = -(2 * (x * y)) := by
      rw [← Int.neg_add (a := x * y) (b := x * y), ← Int.two_mul (x * y)]
    rw [h2n, Int.add_assoc (x * x) (-(2 * (x * y))) (y * y), Int.add_comm (-(2 * (x * y))) (y * y)]
    rw [← Int.add_assoc (x * x) (y * y) (-(2 * (x * y))), ← Int.sub_eq_add_neg (a := x * x + y * y) (b := 2 * (x * y))]
  rw [expand (absInt a) (absInt b), expand a b, absInt_sq_eq a, absInt_sq_eq b]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left (absInt_mul_nonneg_bound a b) (by decide)) (a * a + b * b)

theorem dn_same_sign_equality_pos {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    pairDiffSq (absInt a) (absInt b) = pairDiffSq a b := by
  have hae : absInt a = a := by
    dsimp [absInt]
    split
    · rfl
    · next hn => exact absurd ha hn
  have hbe : absInt b = b := by
    dsimp [absInt]
    split
    · rfl
    · next hn => exact absurd hb hn
  rw [hae, hbe]

theorem critical_sobolev_exponent_three_d : (2 * 2 : Nat) / (2 - 1) = 4 := rfl

theorem critical_sobolev_bounds {n : Int} (hn : 2 <= n) :
    2 * (n - 1) < 2 * n /\ 2 * n <= 4 * (n - 1) := by
  refine ⟨Int.mul_lt_mul_of_pos_left (by
    have ha := Int.add_lt_add_left (by decide : (-1 : Int) < 0) n
    rw [← Int.sub_eq_add_neg, Int.add_zero] at ha
    exact ha) (by decide), ?_⟩
  rw [Int.mul_sub 4 n 1, Int.mul_one]
  have h1 : 2 * n <= 4 * n - 4 := by
    have h2 : 4 <= 2 * n := Int.mul_le_mul_of_nonneg_left hn (by decide)
    have hadd := Int.add_le_add_right h2 (2 * n - 4)
    have h44 : 4 + (2 * n - 4) = 2 * n := by
      rw [Int.add_comm 4 (2 * n - 4), Int.sub_add_cancel]
    have h22 : 2 * n + (2 * n - 4) = 4 * n - 4 := by
      rw [Int.sub_eq_add_neg (a := 2 * n) (b := 4), ← Int.add_assoc (2 * n) (2 * n) (-4)]
      have h4n : 2 * n + 2 * n = 4 * n := by
        rw [← Int.add_mul 2 2 n]
        rfl
      rw [h4n, ← Int.sub_eq_add_neg (a := 4 * n) (b := 4)]
    rw [h44, h22] at hadd
    exact hadd
  exact h1

theorem vector_v0_norm_bound {v0 ener : Int} (h : v0 <= ener) (hv : 0 <= v0) :
    0 <= ener - v0 /\ 0 <= ener := ⟨Int.sub_nonneg.mpr h, Int.le_trans hv h⟩

theorem antipodal_moment_cancel (c : Int) : 1 * c + (-1) * c = 0 := by
  rw [Int.one_mul, Int.neg_mul 1 c, Int.one_mul, Int.add_right_neg]

theorem dn_eigenvalue_spectral_gap (k ener : Int) (hk : 1 <= k) (he : 0 <= ener) :
    ener <= k * ener := by
  have h := Int.mul_le_mul_of_nonneg_right hk he
  rw [Int.one_mul] at h
  exact h

theorem dn_zero_mode_constant_annihilation (c : Int) : pairDiffSq c c = 0 := by
  dsimp [pairDiffSq]
  rw [Int.sub_self, Int.mul_zero]

theorem symmetric_kernel_nonneg_energy {k d : Int} (hk : 0 <= k) (hd : 0 <= d) :
    0 <= k * d := Int.mul_nonneg hk hd

theorem sphere_center_mass_zero {mPos mNeg : Int} (h : mPos = mNeg) : mPos - mNeg = 0 := by
  rw [h, Int.sub_self]

theorem harmonic_extension_dirichlet_nonneg (gx gy gz : Int) :
    0 <= gx * gx + gy * gy + gz * gz :=
  Int.add_nonneg (Int.add_nonneg (sobolev_sq_nonneg gx) (sobolev_sq_nonneg gy)) (sobolev_sq_nonneg gz)

theorem trace_norm_doubling_pos {u : Int} (h : 0 < u) : 0 < 2 * u :=
  Int.mul_pos (by decide) h

theorem two_pi_denominator_bracket : (6 : Int) < 2 * 3 + 1 := by
  decide

theorem unit_ball_boundary_dim (n : Nat) (hn : 2 <= n) : 0 < n - 1 := by
  have h1 : 1 <= n - 1 := by
    have hs := Nat.sub_le_sub_right hn 1
    exact hs
  exact h1

theorem subharmonic_convex_combination {a b w : Int} (ha : 0 <= a) (hb : 0 <= b) (hw : 0 <= w) :
    0 <= w * (a + b) := Int.mul_nonneg hw (Int.add_nonneg ha hb)

theorem boundary_moment_commutator_symm (a b : Int) : a * b - b * a = 0 := by
  rw [Int.mul_comm a b, Int.sub_self]

theorem trace_inequality_slack {rhs lhs : Int} (h : lhs <= rhs) : 0 <= rhs - lhs :=
  Int.sub_nonneg.mpr h

end SharpSobolevTraceUnitBall
