namespace FrenkelOperatorTraceFormula

/-- Eigenvalue positive part `max 0 x`. -/
def eigPos (x : Int) : Int := if 0 <= x then x else 0

/-- Eigenvalue negative part `max 0 (-x)`. -/
def eigNeg (x : Int) : Int := if x <= 0 then -x else 0

/-- Trace norm `|x| = eigPos x + eigNeg x`. -/
def eigAbs (x : Int) : Int := eigPos x + eigNeg x

/-- Eigenvalue shift `lam - s`. -/
def shiftEig (lam s : Int) : Int := lam - s

theorem eigPos_nonneg (x : Int) : 0 <= eigPos x := by
  dsimp [eigPos]
  split
  · next h => exact h
  · exact Int.le_refl 0

theorem eigNeg_nonneg (x : Int) : 0 <= eigNeg x := by
  dsimp [eigNeg]
  split
  · next h =>
      have t := Int.neg_le_neg h
      rw [Int.neg_zero] at t
      exact t
  · exact Int.le_refl 0

theorem eig_decomp_identity (x : Int) :
    eigPos x - eigNeg x = x := by
  dsimp [eigPos, eigNeg]
  split <;> split
  · next h1 h2 =>
      have h0 : x = 0 := Int.le_antisymm h2 h1
      subst h0
      rfl
  · exact Int.sub_zero x
  · rw [Int.zero_sub, Int.neg_neg]
  · next h1 h2 => exact absurd (Int.le_of_lt (Int.not_le.mp h1)) h2

theorem eigPos_mul_eigNeg_zero (x : Int) :
    eigPos x * eigNeg x = 0 := by
  dsimp [eigPos, eigNeg]
  split <;> split
  · next h1 h2 =>
      have h0 : x = 0 := Int.le_antisymm h2 h1
      subst h0
      rfl
  · exact Int.mul_zero x
  · exact Int.zero_mul (-x)
  · exact Int.zero_mul 0

theorem eigAbs_nonneg (x : Int) : 0 <= eigAbs x :=
  Int.add_nonneg (eigPos_nonneg x) (eigNeg_nonneg x)

theorem eigPos_le_abs (x : Int) : eigPos x <= eigAbs x := by
  dsimp [eigAbs]
  have ha := Int.add_le_add_left (eigNeg_nonneg x) (eigPos x)
  rw [Int.add_zero] at ha
  exact ha

theorem eigPos_zero_of_nonpos {x : Int} (h : x <= 0) : eigPos x = 0 := by
  dsimp [eigPos]
  split
  · next h0 => exact Int.le_antisymm h h0
  · rfl

theorem eigPos_pos_of_pos {x : Int} (h : 0 < x) : eigPos x = x := by
  dsimp [eigPos]
  split
  · rfl
  · next h0 => exact absurd (Int.le_of_lt h) h0

private theorem eigAbs_eq_if (x : Int) :
    eigAbs x = if 0 <= x then x else -x := by
  dsimp [eigAbs, eigPos, eigNeg]
  split <;> split
  · next h1 h2 =>
      have h0 : x = 0 := Int.le_antisymm h2 h1
      subst h0
      rfl
  · exact Int.add_zero x
  · exact Int.zero_add (-x)
  · next h1 h2 => exact absurd (Int.le_of_lt (Int.not_le.mp h1)) h2

theorem eigAbs_symm (x : Int) : eigAbs (-x) = eigAbs x := by
  rw [eigAbs_eq_if (-x), eigAbs_eq_if x]
  split <;> split
  · next h1 h2 =>
      have hx : x <= 0 := by
        have t := Int.neg_le_neg h1
        rw [Int.neg_zero, Int.neg_neg] at t
        exact t
      have h0 : x = 0 := Int.le_antisymm hx h2
      subst h0
      rfl
  · rfl
  · exact Int.neg_neg x
  · next h1 h2 =>
      have hx : 0 < x := by
        have t := Int.neg_lt_neg (Int.not_le.mp h1)
        rw [Int.neg_zero, Int.neg_neg] at t
        exact t
      exact absurd (Int.le_of_lt hx) h2

theorem shiftEig_monotone_s {lam s1 s2 : Int} (h : s1 <= s2) :
    shiftEig lam s2 <= shiftEig lam s1 := by
  dsimp [shiftEig]
  rw [Int.sub_eq_add_neg (a := lam) (b := s2), Int.sub_eq_add_neg (a := lam) (b := s1)]
  exact Int.add_le_add_left (Int.neg_le_neg h) lam

theorem lebesgue_step_integral_two {t1 t2 : Int} (_h1 : 0 <= t1) (_h2 : t1 <= t2) :
    2 * t1 + 1 * (t2 - t1) = t1 + t2 := by
  rw [Int.one_mul, Int.two_mul]
  rw [Int.add_assoc t1 t1 (t2 - t1), Int.add_comm t1 (t2 - t1), Int.sub_add_cancel]

theorem operator_trace_congruence_symm (a cInv : Int) :
    a * cInv = cInv * a := Int.mul_comm a cInv

theorem det_pos_definite_margin {d1 d2 off : Int} (h : off * off < d1 * d2) :
    0 < d1 * d2 - off * off := Int.sub_pos.mpr h

theorem counting_fn_monotone {n1 n2 : Nat} (_h : n1 <= n2) : 0 <= n2 - n1 :=
  Nat.zero_le (n2 - n1)

theorem hermitian_dim_pos (d : Nat) (hd : 1 <= d) : 0 < d := hd

theorem positive_cone_add_closed {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem eigenvalue_multiplicity_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem pencil_parameter_pos {t : Int} (ht : 0 < t) : 0 < t := ht

theorem spectral_threshold_cancel (s : Int) : shiftEig s s = 0 := Int.sub_self s

theorem real_trace_norm_comm (a b : Int) : a + b = b + a := Int.add_comm a b

end FrenkelOperatorTraceFormula
