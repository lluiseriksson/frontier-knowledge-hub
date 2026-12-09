/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10983
  Zhou & Wang — Three-Band Gell-Mann Hamiltonian Invariants & SO(2) Rotation Symmetry
  (20 theorems, Init-only).
-/

namespace GellMannThreeBandInv

def trH2 (d1 d3 d5 d7 mFlux : Int) : Int :=
  2 * (d3 * d3 + d1 * d1 + mFlux * mFlux + d5 * d5 + d7 * d7)

def detH (d1 d3 d5 d7 : Int) : Int :=
  d3 * (d5 * d5 - d7 * d7) + 2 * (d1 * d5 * d7)

def rotNorm (c s x y : Int) : Int :=
  (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y)

theorem gm_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem trH2_nonneg (d1 d3 d5 d7 mFlux : Int) : 0 <= trH2 d1 d3 d5 d7 mFlux := by
  unfold trH2
  exact Int.mul_nonneg (by decide)
    (Int.add_nonneg
      (Int.add_nonneg
        (Int.add_nonneg (Int.add_nonneg (gm_sq_nonneg d3) (gm_sq_nonneg d1)) (gm_sq_nonneg mFlux))
        (gm_sq_nonneg d5))
      (gm_sq_nonneg d7))

theorem trH2_even_all (d1 d3 d5 d7 mFlux : Int) :
    trH2 (-d1) (-d3) (-d5) (-d7) (-mFlux) = trH2 d1 d3 d5 d7 mFlux := by
  unfold trH2
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem trH2_ge_twice_mSq (d1 d3 d5 d7 mFlux : Int) :
    2 * (mFlux * mFlux) <= trH2 d1 d3 d5 d7 mFlux := by
  unfold trH2
  have h1 : mFlux * mFlux <= d3 * d3 + d1 * d1 + mFlux * mFlux := by
    have ha := Int.add_le_add_right (Int.add_nonneg (gm_sq_nonneg d3) (gm_sq_nonneg d1)) (mFlux * mFlux)
    rw [Int.zero_add] at ha
    exact ha
  have h2 : d3 * d3 + d1 * d1 + mFlux * mFlux <= d3 * d3 + d1 * d1 + mFlux * mFlux + d5 * d5 + d7 * d7 := by
    have ha := Int.add_le_add_left (gm_sq_nonneg d5) (d3 * d3 + d1 * d1 + mFlux * mFlux)
    rw [Int.add_zero] at ha
    have hb := Int.add_le_add_left (gm_sq_nonneg d7) (d3 * d3 + d1 * d1 + mFlux * mFlux + d5 * d5)
    rw [Int.add_zero] at hb
    exact Int.le_trans ha hb
  exact Int.mul_le_mul_of_nonneg_left (Int.le_trans h1 h2) (by decide)

theorem trH2_scale (k d1 d3 d5 d7 mFlux : Int) :
    trH2 (k * d1) (k * d3) (k * d5) (k * d7) (k * mFlux) = k * k * trH2 d1 d3 d5 d7 mFlux := by
  unfold trH2
  have hf : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf d3, hf d1, hf mFlux, hf d5, hf d7]
  rw [<- Int.mul_add (k * k) (d3 * d3) (d1 * d1)]
  rw [<- Int.mul_add (k * k) (d3 * d3 + d1 * d1) (mFlux * mFlux)]
  rw [<- Int.mul_add (k * k) (d3 * d3 + d1 * d1 + mFlux * mFlux) (d5 * d5)]
  rw [<- Int.mul_add (k * k) (d3 * d3 + d1 * d1 + mFlux * mFlux + d5 * d5) (d7 * d7)]
  rw [<- Int.mul_assoc 2 (k * k) _, Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 _]

theorem detH_zero_interband (d3 d5 d7 : Int) :
    detH 0 d3 d5 d7 = d3 * (d5 * d5 - d7 * d7) := by
  unfold detH
  rw [Int.zero_mul, Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem detH_equal_couplings (d1 d3 p : Int) :
    detH d1 d3 p p = 2 * (d1 * p * p) := by
  unfold detH
  rw [Int.sub_self, Int.mul_zero, Int.zero_add]

theorem detH_trivially_zero_of_d5_zero (d1 d3 d7 : Int) :
    detH d1 d3 0 d7 = -(d3 * (d7 * d7)) := by
  unfold detH
  rw [Int.mul_zero 0, Int.zero_sub, Int.mul_neg d3 (d7 * d7), Int.mul_zero d1, Int.zero_mul, Int.mul_zero 2, Int.add_zero]

theorem detH_scale (k d1 d3 d5 d7 : Int) :
    detH (k * d1) (k * d3) (k * d5) (k * d7) = k * k * k * detH d1 d3 d5 d7 := by
  unfold detH
  have hf : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf d5, hf d7, <- Int.mul_sub (k * k) (d5 * d5) (d7 * d7)]
  rw [<- Int.mul_assoc (k * d3) (k * k) (d5 * d5 - d7 * d7)]
  rw [Int.mul_assoc k d3 (k * k), Int.mul_comm d3 (k * k), <- Int.mul_assoc k (k * k) d3]
  rw [Int.mul_assoc (k * (k * k)) d3 (d5 * d5 - d7 * d7)]
  have h1 : k * (k * k) = k * k * k := (Int.mul_assoc k k k).symm
  rw [h1]
  have h2 : 2 * (k * d1 * (k * d5) * (k * d7)) = k * k * k * (2 * (d1 * d5 * d7)) := by
    have hm1 : k * d1 * (k * d5) * (k * d7) = k * k * k * (d1 * d5 * d7) := by
      rw [Int.mul_assoc k d1 (k * d5), Int.mul_comm d1 (k * d5), Int.mul_assoc k d5 d1]
      rw [<- Int.mul_assoc k k (d5 * d1), Int.mul_comm d5 d1]
      rw [<- Int.mul_assoc (k * k * (d1 * d5)) k d7, Int.mul_assoc (k * k) (d1 * d5) k]
      rw [Int.mul_comm (d1 * d5) k, <- Int.mul_assoc (k * k) k (d1 * d5), Int.mul_assoc (k * k * k) (d1 * d5) d7]
    rw [hm1, <- Int.mul_assoc 2 (k * k * k) (d1 * d5 * d7), Int.mul_comm 2 (k * k * k), Int.mul_assoc (k * k * k) 2 (d1 * d5 * d7)]
  rw [h2, <- Int.mul_add (k * k * k) _ _]

theorem detH_odd_flip (d1 d3 d5 d7 : Int) :
    detH (-d1) (-d3) (-d5) (-d7) = -detH d1 d3 d5 d7 := by
  have h := detH_scale (-1) d1 d3 d5 d7
  have h1 : forall x : Int, (-1 : Int) * x = -x := by
    intro x
    rw [Int.neg_mul 1 x, Int.one_mul]
  rw [h1 d1, h1 d3, h1 d5, h1 d7] at h
  have hc : (-1 : Int) * (-1) * (-1) = -1 := rfl
  rw [hc, h1 (detH d1 d3 d5 d7)] at h
  exact h

theorem detH_swap_57 (d1 d3 d5 d7 : Int) : detH d1 (-d3) d7 d5 = detH d1 d3 d5 d7 := by
  unfold detH
  have hs : -d3 * (d7 * d7 - d5 * d5) = d3 * (d5 * d5 - d7 * d7) := by
    rw [Int.neg_mul d3 (d7 * d7 - d5 * d5), <- Int.mul_neg d3 (d7 * d7 - d5 * d5)]
    rw [@Int.sub_eq_add_neg (d7 * d7) (d5 * d5), @Int.neg_add (d7 * d7) (-(d5 * d5)), Int.neg_neg]
    rw [Int.add_comm (-(d7 * d7)) (d5 * d5), <- @Int.sub_eq_add_neg (d5 * d5) (d7 * d7)]
  rw [hs, Int.mul_assoc d1 d7 d5, Int.mul_comm d7 d5, <- Int.mul_assoc d1 d5 d7]

theorem rotNorm_id (c s x y : Int) :
    rotNorm c s x y = (c * c + s * s) * (x * x + y * y) := by
  unfold rotNorm
  have hs : forall a b : Int, (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
    intro a b
    rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
    rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
    rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
    rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
    rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
    rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]
  have ha : forall a b : Int, (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
    intro a b
    rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
    rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
    rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
    rw [<- Int.two_mul (a * b)]
  rw [hs (c * x) (s * y), ha (s * x) (c * y)]
  have hxy : forall u v : Int, (u * v) * (u * v) = (u * u) * (v * v) := by
    intro u v
    rw [Int.mul_assoc u v (u * v), Int.mul_comm v (u * v), Int.mul_assoc u v v, <- Int.mul_assoc u u (v * v)]
  have hcr1 : (c * x) * (s * y) = c * s * (x * y) := by
    rw [Int.mul_assoc c x (s * y), Int.mul_comm x (s * y), Int.mul_assoc s y x, Int.mul_comm y x]
    rw [<- Int.mul_assoc c s (x * y)]
  have hcr2 : (s * x) * (c * y) = c * s * (x * y) := by
    rw [Int.mul_assoc s x (c * y), Int.mul_comm x (c * y), Int.mul_assoc c y x, Int.mul_comm y x]
    rw [<- Int.mul_assoc s c (x * y), Int.mul_comm s c]
  rw [hxy c x, hxy s y, hxy s x, hxy c y, hcr1, hcr2]
  rw [Int.add_mul (c * c) (s * s) (x * x + y * y), Int.mul_add (c * c) (x * x) (y * y), Int.mul_add (s * s) (x * x) (y * y)]
  have hcancel : forall p1 p2 q1 q2 t : Int, ((p1 + q2) - t) + ((q1 + p2) + t) = (p1 + p2) + (q1 + q2) := by
    intro p1 p2 q1 q2 t
    rw [@Int.sub_eq_add_neg (p1 + q2) t, Int.add_assoc (p1 + q2) (-t) ((q1 + p2) + t)]
    rw [Int.add_comm (-t) ((q1 + p2) + t), Int.add_assoc (q1 + p2) t (-t), Int.add_right_neg, Int.add_zero]
    rw [Int.add_assoc p1 q2 (q1 + p2), Int.add_comm q2 (q1 + p2), Int.add_assoc q1 p2 q2]
    rw [<- Int.add_assoc q1 p2 q2, Int.add_comm q1 p2, Int.add_assoc p2 q1 q2, <- Int.add_assoc p1 p2 (q1 + q2)]
  exact hcancel (c * c * (x * x)) (c * c * (y * y)) (s * s * (x * x)) (s * s * (y * y)) (2 * (c * s * (x * y)))

theorem rotNorm_orthogonal {c s x y : Int} (hu : c * c + s * s = 1) :
    rotNorm c s x y = x * x + y * y := by
  rw [rotNorm_id, hu, Int.one_mul]

theorem rotNorm_nonneg (c s x y : Int) : 0 <= rotNorm c s x y := by
  unfold rotNorm
  exact Int.add_nonneg (gm_sq_nonneg _) (gm_sq_nonneg _)

theorem rotNorm_zero_angle (x y : Int) : rotNorm 1 0 x y = x * x + y * y := by
  apply rotNorm_orthogonal
  rfl

theorem rotNorm_quarter_turn (x y : Int) : rotNorm 0 1 x y = x * x + y * y := by
  apply rotNorm_orthogonal
  rfl

theorem detH_zero_all (d1 d3 : Int) : detH d1 d3 0 0 = 0 := by
  unfold detH
  rw [Int.mul_zero 0, Int.sub_self, Int.mul_zero d3, Int.mul_zero d1, Int.zero_mul, Int.mul_zero 2, Int.add_zero]

theorem trH2_ge_twice_d3Sq (d1 d3 d5 d7 mFlux : Int) :
    2 * (d3 * d3) <= trH2 d1 d3 d5 d7 mFlux := by
  unfold trH2
  have h1 := Int.add_le_add_left (gm_sq_nonneg d1) (d3 * d3)
  rw [Int.add_zero] at h1
  have h2 := Int.add_le_add_left (gm_sq_nonneg mFlux) (d3 * d3 + d1 * d1)
  rw [Int.add_zero] at h2
  have h3 := Int.add_le_add_left (gm_sq_nonneg d5) (d3 * d3 + d1 * d1 + mFlux * mFlux)
  rw [Int.add_zero] at h3
  have h4 := Int.add_le_add_left (gm_sq_nonneg d7) (d3 * d3 + d1 * d1 + mFlux * mFlux + d5 * d5)
  rw [Int.add_zero] at h4
  exact Int.mul_le_mul_of_nonneg_left (Int.le_trans (Int.le_trans h1 h2) (Int.le_trans h3 h4)) (by decide)

theorem rotNorm_comm_xy (c s x y : Int) : rotNorm c s y x = rotNorm c s x y := by
  rw [rotNorm_id, rotNorm_id, Int.add_comm (y * y) (x * x)]

theorem rotNorm_neg_angle (c s x y : Int) : rotNorm c (-s) x (-y) = rotNorm c s x y := by
  rw [rotNorm_id, rotNorm_id, Int.neg_mul_neg, Int.neg_mul_neg]

end GellMannThreeBandInv
