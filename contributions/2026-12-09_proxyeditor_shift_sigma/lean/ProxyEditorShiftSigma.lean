/-
  arXiv:2612.10888 — ProxyEditor Shifted Flow-Matching Schedule Enclosure & Semigroup Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ProxyEditorShiftSigma

def sigNum (s u : Int) : Int := s * u

def sigDen (s u denU : Int) : Int := (denU - u) + s * u

def sigSlack (s u denU : Int) : Int := sigDen s u denU - sigNum s u

theorem pe_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem sigNum_nonneg {s u : Int} (hs : 0 <= s) (hu : 0 <= u) : 0 <= sigNum s u :=
  Int.mul_nonneg hs hu

theorem sigNum_zero_u (s : Int) : sigNum s 0 = 0 := by
  unfold sigNum
  rw [Int.mul_zero]

theorem sigNum_zero_s (u : Int) : sigNum 0 u = 0 := by
  unfold sigNum
  rw [Int.zero_mul]

theorem sigSlack_exact (s u denU : Int) : sigSlack s u denU = denU - u := by
  unfold sigSlack sigDen sigNum
  rw [Int.add_sub_cancel]

theorem sigNum_le_den {s u denU : Int} (hu : u <= denU) :
    sigNum s u <= sigDen s u denU := by
  apply Int.le_of_sub_nonneg
  change 0 <= sigSlack s u denU
  rw [sigSlack_exact]
  exact Int.sub_nonneg_of_le hu

theorem sigDen_at_zero (s denU : Int) : sigDen s 0 denU = denU := by
  unfold sigDen
  rw [Int.sub_zero, Int.mul_zero, Int.add_zero]

theorem sigDen_at_end (s denU : Int) : sigDen s denU denU = s * denU := by
  unfold sigDen
  rw [Int.sub_self, Int.zero_add]

theorem sigDen_unit_shift (u denU : Int) : sigDen 1 u denU = denU := by
  unfold sigDen
  rw [Int.one_mul, @Int.sub_eq_add_neg denU u, Int.add_assoc denU (-u) u, Int.add_left_neg, Int.add_zero]

theorem sigDen_pos {s u denU : Int} (hs : 0 < s) (hu0 : 0 <= u) (hud : u <= denU) (hdp : 0 < denU) :
    0 < sigDen s u denU := by
  unfold sigDen
  match Int.le_total denU u with
  | Or.inl hdu =>
    have heq : u = denU := Int.le_antisymm hud hdu
    rw [heq, Int.sub_self, Int.zero_add]
    exact Int.mul_pos hs hdp
  | Or.inr _ =>
    have hnn := Int.mul_nonneg (Int.le_of_lt hs) hu0
    match hsub : denU - u with
    | Int.ofNat 0 =>
      have hz : Int.ofNat 0 = (0 : Int) := rfl
      have heq : denU = u := by
        have h0 := Int.sub_add_cancel denU u
        rw [hsub, hz, Int.zero_add] at h0
        exact h0.symm
      rw [hz, Int.zero_add, <- heq]
      exact Int.mul_pos hs hdp
    | Int.ofNat (k + 1) =>
      have hpos : (0 : Int) < Int.ofNat (k + 1) := Int.ofNat_lt.mpr (Nat.succ_pos k)
      have ha := Int.add_le_add_left hnn (denU - u)
      rw [Int.add_zero, hsub] at ha
      exact Int.lt_of_lt_of_le hpos ha
    | Int.negSucc k =>
      have hle : 0 <= denU - u := Int.sub_nonneg_of_le hud
      rw [hsub] at hle
      have hlt : Int.negSucc k < 0 := Int.negSucc_lt_zero k
      exact False.elim (Int.lt_irrefl 0 (Int.lt_of_le_of_lt hle hlt))

theorem sigDen_scale (s k u denU : Int) : sigDen s (k * u) (k * denU) = k * sigDen s u denU := by
  unfold sigDen
  rw [<- Int.mul_sub k denU u, <- Int.mul_assoc s k u, Int.mul_comm s k, Int.mul_assoc k s u]
  rw [<- Int.mul_add k (denU - u) (s * u)]

theorem sigDen_mono_s {s1 s2 u denU : Int} (hu : 0 <= u) (hs : s1 <= s2) :
    sigDen s1 u denU <= sigDen s2 u denU := by
  unfold sigDen
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hs hu) (denU - u)

theorem sigNum_mono_u {s u1 u2 : Int} (hs : 0 <= s) (hu : u1 <= u2) :
    sigNum s u1 <= sigNum s u2 :=
  Int.mul_le_mul_of_nonneg_left hu hs

theorem sigNum_mono_s {s1 s2 u : Int} (hu : 0 <= u) (hs : s1 <= s2) :
    sigNum s1 u <= sigNum s2 u :=
  Int.mul_le_mul_of_nonneg_right hs hu

theorem sig_cross_mono {s u1 u2 denU : Int} (hs : 0 <= s) (hd : 0 <= denU) (hu : u1 <= u2) :
    sigNum s u1 * sigDen s u2 denU <= sigNum s u2 * sigDen s u1 denU := by
  unfold sigNum sigDen
  rw [Int.mul_add (s * u1) (denU - u2) (s * u2), Int.mul_add (s * u2) (denU - u1) (s * u1)]
  rw [Int.mul_comm (s * u1) (s * u2)]
  apply Int.add_le_add_right
  rw [Int.mul_sub (s * u1) denU u2, Int.mul_sub (s * u2) denU u1]
  rw [Int.mul_assoc s u1 u2, Int.mul_assoc s u2 u1, Int.mul_comm u2 u1]
  apply Int.sub_le_sub_right
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hu hs) hd

theorem sig_semigroup_num (s1 s2 u : Int) :
    sigNum s2 (sigNum s1 u) = sigNum (s2 * s1) u := by
  unfold sigNum
  rw [Int.mul_assoc s2 s1 u]

theorem sig_semigroup_den (s1 s2 u denU : Int) :
    sigDen s2 (sigNum s1 u) (sigDen s1 u denU) = sigDen (s2 * s1) u denU := by
  unfold sigDen sigNum
  rw [Int.add_sub_cancel, <- Int.mul_assoc s2 s1 u]

theorem sig_dual_flip_sum (s u denU : Int) :
    sigNum s u + sigDen s u denU - sigNum s u = sigDen s u denU := by
  rw [Int.add_comm (sigNum s u) (sigDen s u denU)]
  exact Int.add_sub_cancel (sigDen s u denU) (sigNum s u)

theorem sigDen_anti_u {s u1 u2 denU : Int} (hs : s <= 1) (hu : u1 <= u2) :
    sigDen s u2 denU <= sigDen s u1 denU := by
  have hd : sigDen s u1 denU - sigDen s u2 denU = (1 - s) * (u2 - u1) := by
    unfold sigDen
    rw [Int.mul_sub (1 - s) u2 u1, Int.sub_mul 1 s u2, Int.sub_mul 1 s u1, Int.one_mul, Int.one_mul]
    rw [@Int.sub_eq_add_neg (denU - u1 + s * u1) (denU - u2 + s * u2), @Int.neg_add (denU - u2) (s * u2)]
    rw [@Int.sub_eq_add_neg denU u1, @Int.sub_eq_add_neg denU u2, @Int.neg_add denU (-u2), Int.neg_neg]
    rw [Int.add_assoc (denU + -u1) (s * u1) ((-denU + u2) + -(s * u2))]
    rw [Int.add_comm (s * u1) ((-denU + u2) + -(s * u2))]
    rw [Int.add_assoc (-denU + u2) (-(s * u2)) (s * u1)]
    rw [<- Int.add_assoc (denU + -u1) (-denU + u2) (-(s * u2) + s * u1)]
    rw [Int.add_assoc denU (-u1) (-denU + u2), Int.add_comm (-u1) (-denU + u2), Int.add_assoc (-denU) u2 (-u1)]
    rw [<- Int.add_assoc denU (-denU) (u2 + -u1), Int.add_right_neg, Int.zero_add]
    rw [Int.add_comm (-(s * u2)) (s * u1)]
    rw [@Int.sub_eq_add_neg (u2 - s * u2) (u1 - s * u1), @Int.sub_eq_add_neg u2 (s * u2), @Int.sub_eq_add_neg u1 (s * u1)]
    rw [@Int.neg_add u1 (-(s * u1)), Int.neg_neg]
    rw [Int.add_assoc u2 (-(s * u2)) (-u1 + s * u1), Int.add_comm (-(s * u2)) (-u1 + s * u1)]
    rw [Int.add_assoc (-u1) (s * u1) (-(s * u2)), <- Int.add_assoc u2 (-u1) (s * u1 + -(s * u2))]
  apply Int.le_of_sub_nonneg
  change 0 <= sigDen s u1 denU - sigDen s u2 denU
  rw [hd]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hs) (Int.sub_nonneg_of_le hu)

theorem sigDen_ge_rem {s u denU : Int} (hs : 0 <= s) (hu : 0 <= u) :
    denU - u <= sigDen s u denU := by
  unfold sigDen
  have h := Int.add_le_add_left (Int.mul_nonneg hs hu) (denU - u)
  rw [Int.add_zero] at h
  exact h

end ProxyEditorShiftSigma
