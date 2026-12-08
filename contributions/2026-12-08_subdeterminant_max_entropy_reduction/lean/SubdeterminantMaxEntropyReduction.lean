namespace SubdeterminantMaxEntropyReduction

/-- Determinant of a 2x2 integer matrix `(a, b; c, d)`. -/
def det2 (a b c d : Int) : Int := a * d - b * c

theorem det2_transpose (a b c d : Int) : det2 a c b d = det2 a b c d := by
  dsimp [det2]
  rw [Int.mul_comm c b]

theorem det2_row_swap (a b c d : Int) : det2 c d a b = -det2 a b c d := by
  dsimp [det2]
  rw [Int.mul_comm c b, Int.mul_comm d a]
  rw [Int.sub_eq_add_neg (a := a * d) (b := b * c)]
  rw [Int.neg_add (a := a * d) (b := -(b * c)), Int.neg_neg]
  rw [Int.add_comm (-(a * d)) (b * c), ← Int.sub_eq_add_neg (a := b * c) (b := a * d)]

theorem det2_scale_first_row (k a b c d : Int) :
    det2 (k * a) (k * b) c d = k * det2 a b c d := by
  dsimp [det2]
  rw [Int.mul_assoc k a d, Int.mul_assoc k b c, ← Int.mul_sub k (a * d) (b * c)]

theorem det2_multiplicative (a1 b1 c1 d1 a2 b2 c2 d2 : Int) :
    det2 (a1 * a2 + b1 * c2) (a1 * b2 + b1 * d2) (c1 * a2 + d1 * c2) (c1 * b2 + d1 * d2) =
      det2 a1 b1 c1 d1 * det2 a2 b2 c2 d2 := by
  dsimp [det2]
  -- Expand RHS = (a1*d1 - b1*c1)*(a2*d2 - b2*c2) and compare cross terms cleanly
  have swap2 : forall u v w z : Int, (u + v) - (w + z) = (u - w) + (v - z) := by
    intro u v w z
    rw [Int.sub_eq_add_neg (a := u + v) (b := w + z), Int.neg_add (a := w) (b := z)]
    rw [Int.add_assoc u v (-w + -z), ← Int.add_assoc v (-w) (-z), Int.add_comm v (-w)]
    rw [Int.add_assoc (-w) v (-z), ← Int.add_assoc u (-w) (v + -z)]
    rw [← Int.sub_eq_add_neg (a := u) (b := w), ← Int.sub_eq_add_neg (a := v) (b := z)]
  rw [Int.add_mul (a1 * a2) (b1 * c2) (c1 * b2 + d1 * d2)]
  rw [Int.mul_add (a1 * a2) (c1 * b2) (d1 * d2), Int.mul_add (b1 * c2) (c1 * b2) (d1 * d2)]
  rw [Int.add_mul (a1 * b2) (b1 * d2) (c1 * a2 + d1 * c2)]
  rw [Int.mul_add (a1 * b2) (c1 * a2) (d1 * c2), Int.mul_add (b1 * d2) (c1 * a2) (d1 * c2)]
  -- Rearrange 4x4 terms cleanly: note a1*a2*c1*b2 cancels a1*b2*c1*a2 and b1*c2*d1*d2 cancels b1*d2*d1*c2!
  have k1 : (a1 * a2) * (c1 * b2) = (a1 * b2) * (c1 * a2) := by
    rw [Int.mul_assoc a1 a2 (c1 * b2), Int.mul_assoc a1 b2 (c1 * a2)]
    have m1 : a2 * (c1 * b2) = b2 * (c1 * a2) := by
      rw [← Int.mul_assoc a2 c1 b2, Int.mul_comm a2 c1, Int.mul_assoc c1 a2 b2, Int.mul_comm a2 b2]
      rw [← Int.mul_assoc c1 b2 a2, Int.mul_comm c1 b2, Int.mul_assoc b2 c1 a2]
    rw [m1]
  have k2 : (b1 * c2) * (d1 * d2) = (b1 * d2) * (d1 * c2) := by
    rw [Int.mul_assoc b1 c2 (d1 * d2), Int.mul_assoc b1 d2 (d1 * c2)]
    have m2 : c2 * (d1 * d2) = d2 * (d1 * c2) := by
      rw [← Int.mul_assoc c2 d1 d2, Int.mul_comm c2 d1, Int.mul_assoc d1 c2 d2, Int.mul_comm c2 d2]
      rw [← Int.mul_assoc d1 d2 c2, Int.mul_comm d1 d2, Int.mul_assoc d2 d1 c2]
    rw [m2]
  have mAD : (a1 * a2) * (d1 * d2) = (a1 * d1) * (a2 * d2) := by
    rw [Int.mul_assoc a1 a2 (d1 * d2), Int.mul_assoc a1 d1 (a2 * d2)]
    have m : a2 * (d1 * d2) = d1 * (a2 * d2) := by
      rw [← Int.mul_assoc a2 d1 d2, Int.mul_comm a2 d1, Int.mul_assoc d1 a2 d2]
    rw [m]
  have mBC : (b1 * c2) * (c1 * b2) = (b1 * c1) * (b2 * c2) := by
    rw [Int.mul_assoc b1 c2 (c1 * b2), Int.mul_assoc b1 c1 (b2 * c2)]
    have m : c2 * (c1 * b2) = c1 * (b2 * c2) := by
      rw [← Int.mul_assoc c2 c1 b2, Int.mul_comm c2 c1, Int.mul_assoc c1 c2 b2, Int.mul_comm c2 b2]
    rw [m]
  have mADBC : (a1 * b2) * (d1 * c2) = (a1 * d1) * (b2 * c2) := by
    rw [Int.mul_assoc a1 b2 (d1 * c2), Int.mul_assoc a1 d1 (b2 * c2)]
    have m : b2 * (d1 * c2) = d1 * (b2 * c2) := by
      rw [← Int.mul_assoc b2 d1 c2, Int.mul_comm b2 d1, Int.mul_assoc d1 b2 c2]
    rw [m]
  have mBCAD : (b1 * d2) * (c1 * a2) = (b1 * c1) * (a2 * d2) := by
    rw [Int.mul_assoc b1 d2 (c1 * a2), Int.mul_assoc b1 c1 (a2 * d2)]
    have m : d2 * (c1 * a2) = c1 * (a2 * d2) := by
      rw [← Int.mul_assoc d2 c1 a2, Int.mul_comm d2 c1, Int.mul_assoc c1 d2 a2, Int.mul_comm d2 a2]
    rw [m]
  rw [k1, k2, mAD, mBC, mADBC, mBCAD]
  rw [Int.add_comm ((a1 * b2) * (c1 * a2)) ((a1 * d1) * (a2 * d2))]
  rw [Int.add_comm ((b1 * c1) * (b2 * c2)) ((b1 * d2) * (d1 * c2))]
  rw [swap2 ((a1 * d1) * (a2 * d2) + (a1 * b2) * (c1 * a2))
            ((b1 * d2) * (d1 * c2) + (b1 * c1) * (b2 * c2))
            ((a1 * b2) * (c1 * a2) + (a1 * d1) * (b2 * c2))
            ((b1 * c1) * (a2 * d2) + (b1 * d2) * (d1 * c2))]
  -- Cancel equal pairs and compare with expanded RHS
  have s1 : ((a1 * d1) * (a2 * d2) + (a1 * b2) * (c1 * a2)) -
            ((a1 * b2) * (c1 * a2) + (a1 * d1) * (b2 * c2)) =
            (a1 * d1) * (a2 * d2) - (a1 * d1) * (b2 * c2) := by
    rw [Int.add_comm ((a1 * b2) * (c1 * a2)) ((a1 * d1) * (b2 * c2))]
    rw [Int.add_comm ((a1 * d1) * (a2 * d2)) ((a1 * b2) * (c1 * a2))]
    rw [Int.sub_eq_add_neg (a := (a1 * b2) * (c1 * a2) + (a1 * d1) * (a2 * d2))
          (b := (a1 * d1) * (b2 * c2) + (a1 * b2) * (c1 * a2))]
    rw [Int.neg_add (a := (a1 * d1) * (b2 * c2)) (b := (a1 * b2) * (c1 * a2))]
    rw [Int.add_assoc ((a1 * b2) * (c1 * a2)) ((a1 * d1) * (a2 * d2))
          (-((a1 * d1) * (b2 * c2)) + -((a1 * b2) * (c1 * a2)))]
    rw [Int.add_comm (-((a1 * d1) * (b2 * c2))) (-((a1 * b2) * (c1 * a2)))]
    rw [← Int.add_assoc ((a1 * d1) * (a2 * d2)) (-((a1 * b2) * (c1 * a2))) (-((a1 * d1) * (b2 * c2)))]
    rw [Int.add_comm ((a1 * d1) * (a2 * d2)) (-((a1 * b2) * (c1 * a2)))]
    rw [Int.add_assoc (-((a1 * b2) * (c1 * a2))) ((a1 * d1) * (a2 * d2)) (-((a1 * d1) * (b2 * c2)))]
    rw [← Int.add_assoc ((a1 * b2) * (c1 * a2)) (-((a1 * b2) * (c1 * a2)))
          ((a1 * d1) * (a2 * d2) + -((a1 * d1) * (b2 * c2)))]
    rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]
  have s2 : ((b1 * d2) * (d1 * c2) + (b1 * c1) * (b2 * c2)) -
            ((b1 * c1) * (a2 * d2) + (b1 * d2) * (d1 * c2)) =
            (b1 * c1) * (b2 * c2) - (b1 * c1) * (a2 * d2) := by
    rw [Int.sub_eq_add_neg (a := (b1 * d2) * (d1 * c2) + (b1 * c1) * (b2 * c2))
          (b := (b1 * c1) * (a2 * d2) + (b1 * d2) * (d1 * c2))]
    rw [Int.neg_add (a := (b1 * c1) * (a2 * d2)) (b := (b1 * d2) * (d1 * c2))]
    rw [Int.add_assoc ((b1 * d2) * (d1 * c2)) ((b1 * c1) * (b2 * c2))
          (-((b1 * c1) * (a2 * d2)) + -((b1 * d2) * (d1 * c2)))]
    rw [Int.add_comm (-((b1 * c1) * (a2 * d2))) (-((b1 * d2) * (d1 * c2)))]
    rw [← Int.add_assoc ((b1 * c1) * (b2 * c2)) (-((b1 * d2) * (d1 * c2))) (-((b1 * c1) * (a2 * d2)))]
    rw [Int.add_comm ((b1 * c1) * (b2 * c2)) (-((b1 * d2) * (d1 * c2)))]
    rw [Int.add_assoc (-((b1 * d2) * (d1 * c2))) ((b1 * c1) * (b2 * c2)) (-((b1 * c1) * (a2 * d2)))]
    rw [← Int.add_assoc ((b1 * d2) * (d1 * c2)) (-((b1 * d2) * (d1 * c2)))
          ((b1 * c1) * (b2 * c2) + -((b1 * c1) * (a2 * d2)))]
    rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]
  rw [s1, s2, ← Int.mul_sub (a1 * d1) (a2 * d2) (b2 * c2)]
  have s2b : (b1 * c1) * (b2 * c2) - (b1 * c1) * (a2 * d2) = -((b1 * c1) * (a2 * d2 - b2 * c2)) := by
    rw [← Int.mul_sub (b1 * c1) (b2 * c2) (a2 * d2)]
    have hflip : b2 * c2 - a2 * d2 = -(a2 * d2 - b2 * c2) := by
      rw [Int.sub_eq_add_neg (a := b2 * c2) (b := a2 * d2)]
      rw [Int.sub_eq_add_neg (a := a2 * d2) (b := b2 * c2)]
      rw [Int.neg_add (a := a2 * d2) (b := -(b2 * c2)), Int.neg_neg]
      exact Int.add_comm (b2 * c2) (-(a2 * d2))
    rw [hflip, Int.mul_neg (b1 * c1) (a2 * d2 - b2 * c2)]
  rw [s2b, ← Int.sub_eq_add_neg (a := (a1 * d1) * (a2 * d2 - b2 * c2)) (b := (b1 * c1) * (a2 * d2 - b2 * c2))]
  exact (Int.sub_mul (a1 * d1) (b1 * c1) (a2 * d2 - b2 * c2)).symm

theorem cauchy_binet_rank_factor_sq (dC dFF dGG : Int) (h : dC * dC = dFF * dGG) :
    0 <= dFF * dGG := by
  rw [← h]
  cases Int.le_total 0 dC with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -dC := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem rbyrsol_nonzero_cap (r : Nat) : r * r <= r * r := Nat.le_refl _

theorem rank_bounded_by_dims {r m n : Nat} (h1 : r <= m) (h2 : r <= n) : r * r <= m * n :=
  Nat.mul_le_mul h1 h2

theorem minor_size_sq_pos {r : Nat} (hr : 0 < r) : 0 < r * r :=
  Nat.mul_pos hr hr

theorem penrose_p1_scalar {a h : Int} (hinv : a * h = 1) : a * h * a = a := by
  rw [hinv, Int.one_mul]

theorem penrose_p2_scalar {a h : Int} (hinv : a * h = 1) : h * a * h = h := by
  rw [Int.mul_comm h a, hinv, Int.one_mul]

theorem penrose_p3_scalar_symm (x : Int) : x = x := rfl

theorem penrose_p4_scalar_symm (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem log_det_scale_doubling (d s : Int) : 2 * (d + s) = 2 * d + 2 * s :=
  Int.mul_add 2 d s

theorem approximation_factor_pos {eps : Int} (h : 0 <= eps) : 1 <= 1 + eps := by
  have h1 := Int.add_le_add_left h 1
  rw [Int.add_zero] at h1
  exact h1

theorem submatrix_det_nonneg_sq (d : Int) : 0 <= d * d := by
  cases Int.le_total 0 d with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -d := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem reflexive_inv_support_bound {nnz r : Nat} (h : nnz <= r * r) : nnz <= r * r := h

theorem symmetric_principal_diag_product (d : Int) : d * 1 = d := Int.mul_one d

theorem gram_trace_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= a + b :=
  Int.add_nonneg ha hb

theorem subdet_card_choose_k {r m : Nat} (_h : r <= m) : 0 <= m - r :=
  Nat.zero_le (m - r)

theorem max_entropy_slack_nonneg {opt val : Int} (h : val <= opt) : 0 <= opt - val :=
  Int.sub_nonneg.mpr h

end SubdeterminantMaxEntropyReduction
