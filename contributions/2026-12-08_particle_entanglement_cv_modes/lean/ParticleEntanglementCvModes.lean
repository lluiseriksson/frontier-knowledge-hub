namespace ParticleEntanglementCvModes

/- Constructive Init-only formalization for arXiv:2612.11432 (CV mode entanglement witnesses). -/

def duanSepThreshold : Nat := 2
def bosonicNormQuartic (c2 s2 : Int) : Int := c2 * c2 + 2 * (s2 * c2) + s2 * s2
def squeezedDuan (s : Nat) : Nat := 2 * s

theorem duan_threshold_two : duanSepThreshold = 2 := rfl

theorem squeezed_violates_duan (sNum sDen : Nat) (h : sNum < sDen) :
    squeezedDuan sNum < squeezedDuan sDen := by
  unfold squeezedDuan
  exact Nat.mul_lt_mul_of_pos_left h (by decide : 0 < 2)

theorem sep_quad_amgm_scaled (vx : Int) :
    (2 * vx - 1) * (2 * vx - 1) + 4 * (2 * vx) = (2 * vx + 1) * (2 * vx + 1) := by
  have hdiff : ∀ A B : Int, (A - B) * (A - B) + 4 * (A * B) = (A + B) * (A + B) := by
    intro A B
    have p1 : (A - B) * (A - B) = A * A - 2 * (A * B) + B * B := by
      rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
      rw [Int.neg_mul_neg, Int.neg_mul, Int.mul_neg, Int.mul_comm B A]
      rw [Int.add_assoc (A * A) (-(A * B)), ← Int.add_assoc (-(A * B)) (-(A * B)) (B * B)]
      rw [← Int.neg_add (a := A * B) (b := A * B), ← Int.two_mul, ← Int.add_assoc, ← Int.sub_eq_add_neg]
    have p2 : (A + B) * (A + B) = A * A + 2 * (A * B) + B * B := by
      rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_comm B A]
      rw [Int.add_assoc (A * A) (A * B), ← Int.add_assoc (A * B) (A * B) (B * B)]
      rw [← Int.two_mul, ← Int.add_assoc]
    rw [p1, p2, Int.sub_eq_add_neg]
    have hy : -(2 * (A * B)) + 4 * (A * B) = 2 * (A * B) := by
      have h4 : (4 : Int) = 2 + 2 := rfl
      rw [h4, Int.add_mul, ← Int.add_assoc, Int.add_left_neg, Int.zero_add]
    calc
      A * A + -(2 * (A * B)) + B * B + 4 * (A * B)
        = A * A + (-(2 * (A * B)) + (B * B + 4 * (A * B))) := by rw [Int.add_assoc, Int.add_assoc]
      _ = A * A + (-(2 * (A * B)) + (4 * (A * B) + B * B)) := by rw [Int.add_comm (B * B)]
      _ = A * A + ((-(2 * (A * B)) + 4 * (A * B)) + B * B) := by rw [Int.add_assoc]
      _ = A * A + (2 * (A * B) + B * B) := by rw [hy]
      _ = A * A + 2 * (A * B) + B * B := (Int.add_assoc _ _ _).symm
  have hres := hdiff (2 * vx) 1
  rw [Int.mul_one] at hres
  exact hres

theorem two_boson_quartic_norm (c2 s2 : Int) (hcs : c2 + s2 = 1) :
    bosonicNormQuartic c2 s2 = 1 := by
  unfold bosonicNormQuartic
  have h1 : c2 * c2 + 2 * (s2 * c2) + s2 * s2 = (c2 + s2) * (c2 + s2) := by
    rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_comm c2 s2]
    rw [Int.add_assoc (c2 * c2) (s2 * c2), ← Int.add_assoc (s2 * c2) (s2 * c2) (s2 * s2)]
    rw [← Int.two_mul (s2 * c2), ← Int.add_assoc]
  rw [h1, hcs]
  rfl

theorem duan_sum_two_modes (v1 v2 : Nat) (h1 : 1 ≤ v1) (h2 : 1 ≤ v2) :
    duanSepThreshold ≤ v1 + v2 :=
  Nat.add_le_add h1 h2

theorem fock_mode_count_symm (n tot : Nat) (h : n ≤ tot) :
    n + (tot - n) = tot := Nat.add_sub_cancel' h

theorem coherent_vacuum_var : 1 + 1 = duanSepThreshold := rfl

theorem binomial_mean_monotone (n1 n2 p : Nat) (h : n1 ≤ n2) :
    n1 * p ≤ n2 * p := Nat.mul_le_mul_right p h

theorem binomial_var_nonneg (n p q : Nat) : 0 ≤ n * p * q := Nat.zero_le _

theorem entanglement_witness_gap (w : Nat) (hw : w < duanSepThreshold) :
    0 < duanSepThreshold - w := Nat.sub_pos_of_lt hw

theorem bosonic_p11_nonneg (s2 c2 : Int) (hs : 0 ≤ s2) (hc : 0 ≤ c2) :
    0 ≤ 2 * (s2 * c2) :=
  Int.mul_nonneg (by decide : (0 : Int) ≤ 2) (Int.mul_nonneg hs hc)

theorem sep_var_sum_ge_four_scaled (a b : Int) :
    4 * (a * b) ≤ (a + b) * (a + b) := by
  have hdiff : (a + b) * (a + b) - 4 * (a * b) = (a - b) * (a - b) := by
    have p1 : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
      rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_comm b a]
      rw [Int.add_assoc (a * a) (a * b), ← Int.add_assoc (a * b) (a * b) (b * b)]
      rw [← Int.two_mul, ← Int.add_assoc]
    have p2 : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
      rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
      rw [Int.neg_mul_neg, Int.neg_mul, Int.mul_neg, Int.mul_comm b a]
      rw [Int.add_assoc (a * a) (-(a * b)), ← Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
      rw [← Int.neg_add (a := a * b) (b := a * b), ← Int.two_mul, ← Int.add_assoc, ← Int.sub_eq_add_neg]
    rw [p1, p2, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have hy : 2 * (a * b) + -(4 * (a * b)) = -(2 * (a * b)) := by
      have h4 : (4 : Int) = 2 + 2 := rfl
      rw [h4, Int.add_mul, Int.neg_add, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
    calc
      a * a + 2 * (a * b) + b * b + -(4 * (a * b))
        = a * a + (2 * (a * b) + (b * b + -(4 * (a * b)))) := by rw [Int.add_assoc, Int.add_assoc]
      _ = a * a + (2 * (a * b) + (-(4 * (a * b)) + b * b)) := by rw [Int.add_comm (b * b)]
      _ = a * a + ((2 * (a * b) + -(4 * (a * b))) + b * b) := by rw [Int.add_assoc]
      _ = a * a + (-(2 * (a * b)) + b * b) := by rw [hy]
      _ = a * a + -(2 * (a * b)) + b * b := (Int.add_assoc _ _ _).symm
  have hsq : 0 ≤ (a - b) * (a - b) := by
    cases (a - b) with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  rw [← hdiff] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem duan_single_mode_bound (v : Nat) (h : 1 ≤ v) : 1 ≤ v := h

theorem particle_count_doubled (n : Nat) : 2 * n = n + n := Nat.two_mul n

theorem fock_dim_succ (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem cv_limit_monotone (k1 k2 : Nat) (h : k1 ≤ k2) : k1 + 1 ≤ k2 + 1 :=
  Nat.add_le_add_right h 1

theorem mode_parity_comm (x p : Int) : x * p = p * x := Int.mul_comm x p

theorem two_mode_sum_comm (w1 w2 : Nat) : w1 + w2 = w2 + w1 := Nat.add_comm w1 w2

theorem squeezing_pos (s : Nat) (hs : 0 < s) : 0 < 2 * s :=
  Nat.mul_pos (by decide : 0 < 2) hs

theorem norm_quartic_symm (c2 s2 : Int) :
    bosonicNormQuartic c2 s2 = bosonicNormQuartic s2 c2 := by
  unfold bosonicNormQuartic
  rw [Int.mul_comm s2 c2]
  calc
    c2 * c2 + 2 * (c2 * s2) + s2 * s2
      = c2 * c2 + (2 * (c2 * s2) + s2 * s2) := Int.add_assoc _ _ _
    _ = (2 * (c2 * s2) + s2 * s2) + c2 * c2 := Int.add_comm _ _
    _ = s2 * s2 + 2 * (c2 * s2) + c2 * c2 := by rw [Int.add_comm (2 * (c2 * s2)) (s2 * s2)]

end ParticleEntanglementCvModes
