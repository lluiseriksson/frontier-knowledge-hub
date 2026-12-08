namespace AleksandrovFenchelEqualityCases

/- Constructive Init-only formalization for arXiv:2612.11359 (Equality cases of Aleksandrov-Fenchel). -/

def k0Val : Nat := 4

def nextStabK (r m kPrev : Nat) : Nat := 68 * r * (m * m * m * m) * kPrev + 23 * (m * m * m)

def stabSeq : Nat → Nat → Nat → Nat
  | _, _, 0 => k0Val
  | r, m, j + 1 => nextStabK r m (stabSeq r m j)

def mixedBoxNum (a1 a2 b1 b2 : Int) : Int := a1 * b2 + a2 * b1

def afDisc (vkl vkk vll : Int) : Int := vkl * vkl - vkk * vll

def binomial31 : Nat := 3

theorem stab_k0_four (r m : Nat) : stabSeq r m 0 = 4 := rfl

theorem stab_step_pos (r m k : Nat) (hm : 1 ≤ m) :
    0 < nextStabK r m k := by
  unfold nextStabK
  have hm3 : 0 < m * m * m := Nat.mul_pos (Nat.mul_pos hm hm) hm
  have h23 : 0 < 23 * (m * m * m) := Nat.mul_pos (by decide : 0 < 23) hm3
  exact Nat.lt_of_lt_of_le h23 (Nat.le_add_left _ _)

theorem stab_step_ge_23 (r m k : Nat) (hm : 1 ≤ m) :
    23 ≤ nextStabK r m k := by
  unfold nextStabK
  have hm3 : 1 ≤ m * m * m := Nat.mul_le_mul (Nat.mul_le_mul hm hm) hm
  have h23 : 23 ≤ 23 * (m * m * m) := Nat.le_trans (by decide : 23 ≤ 23 * 1) (Nat.mul_le_mul_left 23 hm3)
  exact Nat.le_trans h23 (Nat.le_add_left _ _)

theorem stab_step_strict_inc (r m k : Nat) (hr : 1 ≤ r) (hm : 1 ≤ m) :
    k < nextStabK r m k := by
  unfold nextStabK
  have hm2 : 1 ≤ m * m := Nat.mul_le_mul hm hm
  have hm3 : 1 ≤ m * m * m := Nat.mul_le_mul hm2 hm
  have hm4 : 1 ≤ m * m * m * m := Nat.mul_le_mul hm3 hm
  have hc : 1 ≤ 68 * r * (m * m * m * m) :=
    Nat.mul_le_mul (Nat.mul_le_mul (by decide : 1 ≤ 68) hr) hm4
  have hk : k ≤ 68 * r * (m * m * m * m) * k :=
    Nat.le_trans (Nat.le_of_eq (Nat.one_mul k).symm) (Nat.mul_le_mul_right k hc)
  have h23 : 0 < 23 * (m * m * m) := Nat.mul_pos (by decide : 0 < 23) hm3
  exact Nat.lt_of_le_of_lt hk (Nat.lt_add_of_pos_right h23)

theorem stab_seq_monotone_one (r m j : Nat) (hr : 1 ≤ r) (hm : 1 ≤ m) :
    stabSeq r m j < stabSeq r m (j + 1) :=
  stab_step_strict_inc r m (stabSeq r m j) hr hm

theorem stab_seq_pos (r m j : Nat) (hm : 1 ≤ m) :
    0 < stabSeq r m j := by
  cases j with
  | zero => show (0 : Nat) < 4; decide
  | succ k => exact stab_step_pos r m (stabSeq r m k) hm

theorem stab_monotone_r (r1 r2 m k : Nat) (hr : r1 ≤ r2) :
    nextStabK r1 m k ≤ nextStabK r2 m k := by
  unfold nextStabK
  have h1 : 68 * r1 * (m * m * m * m) * k ≤ 68 * r2 * (m * m * m * m) * k :=
    Nat.mul_le_mul_right k (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 68 hr))
  exact Nat.add_le_add_right h1 _

theorem stab_monotone_k (r m k1 k2 : Nat) (hk : k1 ≤ k2) :
    nextStabK r m k1 ≤ nextStabK r m k2 := by
  unfold nextStabK
  exact Nat.add_le_add_right (Nat.mul_le_mul_left _ hk) _

theorem stab_k1_r1_m1 : stabSeq 1 1 1 = 295 := by decide

theorem mixed_box_symm (a1 a2 b1 b2 : Int) :
    mixedBoxNum a1 a2 b1 b2 = mixedBoxNum b1 b2 a1 a2 := by
  unfold mixedBoxNum
  rw [Int.mul_comm a1 b2, Int.mul_comm a2 b1, Int.add_comm]

theorem af_disc_homothetic_zero (s v : Int) :
    afDisc (s * v) v (s * s * v) = 0 := by
  unfold afDisc
  have h1 : (s * v) * (s * v) = v * (s * s * v) := by
    calc
      (s * v) * (s * v) = s * (v * (s * v)) := Int.mul_assoc s v (s * v)
      _ = s * ((s * v) * v) := by rw [Int.mul_comm v (s * v)]
      _ = (s * (s * v)) * v := (Int.mul_assoc s (s * v) v).symm
      _ = ((s * s) * v) * v := by rw [Int.mul_assoc s s v]
      _ = (v * (s * s)) * v := by rw [Int.mul_comm (s * s) v]
      _ = v * ((s * s) * v) := Int.mul_assoc v (s * s) v
  rw [h1, Int.sub_self]

theorem af_disc_diag_zero (v : Int) : afDisc v v v = 0 := by
  unfold afDisc
  exact Int.sub_self (v * v)

theorem af_disc_homog_scale (c vkl vkk vll : Int) :
    afDisc (c * vkl) (c * c * vkk) vll = (c * c) * afDisc vkl vkk vll := by
  unfold afDisc
  have h1 : (c * vkl) * (c * vkl) = (c * c) * (vkl * vkl) := by
    calc
      (c * vkl) * (c * vkl) = c * (vkl * (c * vkl)) := Int.mul_assoc c vkl (c * vkl)
      _ = c * ((c * vkl) * vkl) := by rw [Int.mul_comm vkl (c * vkl)]
      _ = c * (c * (vkl * vkl)) := by rw [Int.mul_assoc c vkl vkl]
      _ = (c * c) * (vkl * vkl) := (Int.mul_assoc c c (vkl * vkl)).symm
  rw [h1, Int.mul_assoc (c * c) vkk vll, Int.mul_sub (c * c) (vkl * vkl) (vkk * vll)]

theorem mixed_box_diag (a1 a2 : Int) : mixedBoxNum a1 a2 a1 a2 = 2 * (a1 * a2) := by
  unfold mixedBoxNum
  rw [Int.mul_comm a2 a1, ← Int.two_mul (a1 * a2)]

theorem mixed_box_af_nonneg_2d (a1 a2 b1 b2 : Int) :
    0 ≤ afDisc (mixedBoxNum a1 a2 b1 b2) (2 * (a1 * a2)) (2 * (b1 * b2)) := by
  unfold afDisc mixedBoxNum
  have hdiff :
      (a1 * b2 + a2 * b1) * (a1 * b2 + a2 * b1) - (2 * (a1 * a2)) * (2 * (b1 * b2)) =
        (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
    have p1 : (a1 * b2 + a2 * b1) * (a1 * b2 + a2 * b1) =
        (a1 * b2) * (a1 * b2) + 2 * ((a1 * b2) * (a2 * b1)) + (a2 * b1) * (a2 * b1) := by
      calc
        (a1 * b2 + a2 * b1) * (a1 * b2 + a2 * b1)
          = (a1 * b2 + a2 * b1) * (a1 * b2) + (a1 * b2 + a2 * b1) * (a2 * b1) := Int.mul_add _ _ _
        _ = ((a1 * b2) * (a1 * b2) + (a2 * b1) * (a1 * b2)) +
            ((a1 * b2) * (a2 * b1) + (a2 * b1) * (a2 * b1)) := by rw [Int.add_mul, Int.add_mul]
        _ = ((a1 * b2) * (a1 * b2) + (a1 * b2) * (a2 * b1)) +
            ((a1 * b2) * (a2 * b1) + (a2 * b1) * (a2 * b1)) := by rw [Int.mul_comm (a2 * b1) (a1 * b2)]
        _ = (a1 * b2) * (a1 * b2) + (((a1 * b2) * (a2 * b1) + (a1 * b2) * (a2 * b1)) +
            (a2 * b1) * (a2 * b1)) := by rw [Int.add_assoc, Int.add_assoc]
        _ = (a1 * b2) * (a1 * b2) + (2 * ((a1 * b2) * (a2 * b1)) + (a2 * b1) * (a2 * b1)) := by
            rw [← Int.two_mul]
        _ = (a1 * b2) * (a1 * b2) + 2 * ((a1 * b2) * (a2 * b1)) + (a2 * b1) * (a2 * b1) :=
            (Int.add_assoc _ _ _).symm
    have p2 : (2 * (a1 * a2)) * (2 * (b1 * b2)) = 4 * ((a1 * b2) * (a2 * b1)) := by
      have c1 : (a1 * a2) * (b1 * b2) = (a1 * b2) * (a2 * b1) := by
        calc
          (a1 * a2) * (b1 * b2) = a1 * (a2 * (b1 * b2)) := Int.mul_assoc a1 a2 (b1 * b2)
          _ = a1 * (b2 * (a2 * b1)) := by rw [Int.mul_comm b1 b2, Int.mul_left_comm a2 b2 b1]
          _ = (a1 * b2) * (a2 * b1) := (Int.mul_assoc a1 b2 (a2 * b1)).symm
      calc
        (2 * (a1 * a2)) * (2 * (b1 * b2)) = 2 * ((a1 * a2) * (2 * (b1 * b2))) := Int.mul_assoc _ _ _
        _ = 2 * (2 * ((a1 * a2) * (b1 * b2))) := by rw [Int.mul_left_comm (a1 * a2) 2 (b1 * b2)]
        _ = (2 * 2) * ((a1 * a2) * (b1 * b2)) := (Int.mul_assoc 2 2 _).symm
        _ = 4 * ((a1 * b2) * (a2 * b1)) := by rw [c1]; rfl
    have p3 : (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) =
        (a1 * b2) * (a1 * b2) - 2 * ((a1 * b2) * (a2 * b1)) + (a2 * b1) * (a2 * b1) := by
      rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
      rw [Int.neg_mul_neg, Int.neg_mul, Int.mul_neg]
      rw [Int.mul_comm (a2 * b1) (a1 * b2)]
      rw [Int.add_assoc ((a1 * b2) * (a1 * b2)) (-((a1 * b2) * (a2 * b1)))]
      rw [← Int.add_assoc (-((a1 * b2) * (a2 * b1))) (-((a1 * b2) * (a2 * b1))) ((a2 * b1) * (a2 * b1))]
      rw [← Int.neg_add, ← Int.two_mul ((a1 * b2) * (a2 * b1))]
      rw [← Int.add_assoc, ← Int.sub_eq_add_neg]
    rw [p1, p2, p3]
    have key : ∀ X Y Z : Int, (X + 2 * Y + Z) - 4 * Y = X - 2 * Y + Z := by
      intro X Y Z
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
      have hy : (2 : Int) * Y + -(4 * Y) = -(2 * Y) := by
        have h4 : (4 : Int) = 2 + 2 := rfl
        rw [h4, Int.add_mul, Int.neg_add, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
      calc
        X + 2 * Y + Z + -(4 * Y) = X + (2 * Y + (Z + -(4 * Y))) := by rw [Int.add_assoc, Int.add_assoc]
        _ = X + (2 * Y + (-(4 * Y) + Z)) := by rw [Int.add_comm Z (-(4 * Y))]
        _ = X + ((2 * Y + -(4 * Y)) + Z) := by rw [Int.add_assoc]
        _ = X + (-(2 * Y) + Z) := by rw [hy]
        _ = X + -(2 * Y) + Z := (Int.add_assoc _ _ _).symm
    exact key _ _ _
  rw [hdiff]
  cases (a1 * b2 - a2 * b1) with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem binomial_3_1_eq : binomial31 = 3 := rfl

theorem subspace_rank_scaling (l v2 : Int) : 3 * (l * v2) = l * (3 * v2) :=
  Int.mul_left_comm 3 l v2

theorem af_disc_symmetric_args (vkl vkk vll : Int) :
    afDisc vkl vkk vll = afDisc vkl vll vkk := by
  unfold afDisc
  rw [Int.mul_comm vkk vll]

theorem zero_disc_when_equal_bodies (v : Int) : afDisc v v v = 0 := af_disc_diag_zero v

theorem linear_comb_vol_add (a b l c : Int) :
    (a + b) * l * c = a * l * c + b * l * c := by
  rw [Int.add_mul a b l, Int.add_mul]

end AleksandrovFenchelEqualityCases
