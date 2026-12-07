namespace GeometricGraphEditingLineProximity

def contractionDegCap (t : Nat) : Nat :=
  64 * (t * t)

def contractionThreshold (t : Nat) : Nat :=
  2 * (8 * t + 2 * t + 2 * (2 * t) * (2 * t))

def scoreRangeBound (b n : Nat) : Nat :=
  b * n + b * (b - 1) / 2

def binarySigCount (b : Nat) : Nat :=
  2 ^ b

def signatureStep (z b : Nat) : Nat :=
  2 * z + b

theorem contraction_cap_zero :
    contractionDegCap 0 = 0 := by decide

theorem contraction_threshold_simplify (t : Nat) :
    contractionThreshold t = 20 * t + 16 * (t * t) := by
  unfold contractionThreshold
  have h1 : 8 * t + 2 * t = 10 * t := by
    rw [← Nat.add_mul]
  have h2 : 2 * (2 * t) * (2 * t) = 8 * (t * t) := by
    rw [Nat.mul_assoc 2 (2 * t) (2 * t)]
    have ha : (2 * t) * (2 * t) = 4 * (t * t) := by
      rw [Nat.mul_assoc 2 t (2 * t), Nat.mul_comm t (2 * t), Nat.mul_assoc 2 t t,
          ← Nat.mul_assoc 2 2 (t * t)]
    rw [ha, ← Nat.mul_assoc 2 4 (t * t)]
  rw [h1, h2, Nat.mul_add, ← Nat.mul_assoc 2 10 t, ← Nat.mul_assoc 2 8 (t * t)]

theorem contraction_cap_exceeds_threshold (t : Nat) (ht : 1 <= t) :
    contractionThreshold t + 1 <= contractionDegCap t := by
  rw [contraction_threshold_simplify]
  unfold contractionDegCap
  have h20 : 20 * t <= 20 * (t * t) := by
    have hmul : 1 * t <= t * t := Nat.mul_le_mul_right t ht
    rw [Nat.one_mul] at hmul
    exact Nat.mul_le_mul_left 20 hmul
  have h1 : 20 * t + 16 * (t * t) + 1 <= 20 * (t * t) + 16 * (t * t) + 1 :=
    Nat.add_le_add_right (Nat.add_le_add_right h20 (16 * (t * t))) 1
  have hsum : 20 * (t * t) + 16 * (t * t) = 36 * (t * t) := by
    rw [← Nat.add_mul]
  rw [hsum] at h1
  have hsq : 1 <= t * t := Nat.mul_le_mul ht ht
  have h28 : 1 <= 28 * (t * t) := by
    have ha : 1 <= 28 := by decide
    exact Nat.le_trans ha (by
      have hb : 28 * 1 <= 28 * (t * t) := Nat.mul_le_mul_left 28 hsq
      rwa [Nat.mul_one] at hb)
  have h64 : 36 * (t * t) + 1 <= 64 * (t * t) := by
    have hadd : 36 * (t * t) + 1 <= 36 * (t * t) + 28 * (t * t) :=
      Nat.add_le_add_left h28 (36 * (t * t))
    have htot : 36 * (t * t) + 28 * (t * t) = 64 * (t * t) := by
      rw [← Nat.add_mul]
    exact Nat.le_trans hadd (Nat.le_of_eq htot)
  exact Nat.le_trans h1 h64

theorem contraction_cap_pos (t : Nat) (ht : 1 <= t) :
    64 <= contractionDegCap t := by
  unfold contractionDegCap
  have hsq : 1 <= t * t := Nat.mul_le_mul ht ht
  have hm : 64 * 1 <= 64 * (t * t) := Nat.mul_le_mul_left 64 hsq
  rwa [Nat.mul_one] at hm

theorem score_bound_zero_edits (n : Nat) :
    scoreRangeBound 0 n = 0 := by
  unfold scoreRangeBound
  rw [Nat.zero_mul, Nat.zero_mul, Nat.zero_div]

theorem score_bound_one_edit (n : Nat) :
    scoreRangeBound 1 n = n := by
  unfold scoreRangeBound
  rw [Nat.one_mul, Nat.sub_self, Nat.mul_zero]
  rfl

theorem score_bound_monotone_n (b n1 n2 : Nat) (h : n1 <= n2) :
    scoreRangeBound b n1 <= scoreRangeBound b n2 := by
  unfold scoreRangeBound
  exact Nat.add_le_add_right (Nat.mul_le_mul_left b h) _

theorem binary_sig_zero :
    binarySigCount 0 = 1 := rfl

theorem binary_sig_succ (b : Nat) :
    binarySigCount (b + 1) = 2 * binarySigCount b := by
  unfold binarySigCount
  rw [Nat.pow_succ, Nat.mul_comm]

theorem binary_sig_pos (b : Nat) :
    1 <= binarySigCount b := by
  induction b with
  | zero => exact Nat.le_refl 1
  | succ m ih =>
    rw [binary_sig_succ]
    have h : 1 * 1 <= 2 * binarySigCount m := Nat.mul_le_mul (by decide : 1 <= 2) ih
    exact h

theorem signature_step_strict_inc (z b : Nat) (hz : 1 <= z) :
    z < signatureStep z b := by
  unfold signatureStep
  have h2z : 2 * z = z + z := by
    have ha : 2 * z = (1 + 1) * z := rfl
    rw [ha, Nat.add_mul, Nat.one_mul]
  rw [h2z, Nat.add_assoc]
  exact Nat.lt_add_of_pos_right (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) (Nat.le_trans hz (Nat.le_add_right z b)))

theorem signature_step_parity_disjoint (z1 z2 : Nat) :
    signatureStep z1 0 ≠ signatureStep z2 1 := by
  unfold signatureStep
  intro h
  have hmod := congrArg (· % 2) h
  have h0 : (2 * z1 + 0) % 2 = 0 := by
    rw [Nat.add_zero, Nat.mul_comm, Nat.mul_mod_left]
  have h1 : (2 * z2 + 1) % 2 = 1 := by
    rw [Nat.mul_add_mod]
  rw [h0, h1] at hmod
  exact Nat.noConfusion hmod

theorem toggle_involution_bool (a b : Bool) :
    xor (xor a b) b = a := by
  cases a <;> cases b <;> rfl

theorem signed_toggle_square (s : Int) (hs : s = 1 ∨ s = -1) :
    s * s = 1 := by
  cases hs with
  | inl h => rw [h]; rfl
  | inr h => rw [h]; rfl

theorem red_edge_bound_monotone (t k1 k2 : Nat) (h : k1 <= k2) :
    2 * t * k1 <= 2 * t * k2 :=
  Nat.mul_le_mul_left (2 * t) h

theorem red_edge_bound_zero_atoms (k : Nat) :
    2 * 0 * k = 0 := by
  rw [Nat.mul_zero, Nat.zero_mul]

theorem universe_multiplier_pos (t : Nat) :
    6 <= 6 * (t + 1) := by
  have h : 6 * 1 <= 6 * (t + 1) := Nat.mul_le_mul_left 6 (Nat.succ_le_succ (Nat.zero_le t))
  rwa [Nat.mul_one] at h

theorem affine_slope_nonone_denom (a : Int) (h : a ≠ 1) :
    1 - a ≠ 0 := by
  intro h0
  apply h
  have hsub : 1 - a + a = 0 + a := congrArg (· + a) h0
  rw [Int.sub_add_cancel, Int.zero_add] at hsub
  exact hsub.symm

theorem contraction_t1_witness :
    contractionThreshold 1 < contractionDegCap 1 := by decide

theorem contraction_t2_witness :
    contractionThreshold 2 < contractionDegCap 2 := by decide

end GeometricGraphEditingLineProximity
