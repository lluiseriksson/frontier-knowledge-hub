/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10966
  Youngman — Blocked Cross-Validation & Penalized GAM-GEV Smoothness Bounds
  (20 theorems, Init-only).
-/

namespace BlockedGevPenalizedLik

def penQuad2 (lam s1 s2 b1 b2 : Int) : Int :=
  lam * (s1 * (b1 * b1) + s2 * (b2 * b2))

def penLogLik2 (l0 lam s1 s2 b1 b2 : Int) : Int :=
  2 * l0 - penQuad2 lam s1 s2 b1 b2

def blockSum3 (l1 l2 l3 : Int) : Int := l1 + l2 + l3

def leaveOut1 (_l1 l2 l3 : Int) : Int := l2 + l3

theorem bg_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem penQuad2_nonneg {lam s1 s2 b1 b2 : Int}
    (hl : 0 <= lam) (hs1 : 0 <= s1) (hs2 : 0 <= s2) :
    0 <= penQuad2 lam s1 s2 b1 b2 := by
  unfold penQuad2
  exact Int.mul_nonneg hl
    (Int.add_nonneg (Int.mul_nonneg hs1 (bg_sq_nonneg b1)) (Int.mul_nonneg hs2 (bg_sq_nonneg b2)))

theorem penLogLik2_le_unpen {l0 lam s1 s2 b1 b2 : Int}
    (hl : 0 <= lam) (hs1 : 0 <= s1) (hs2 : 0 <= s2) :
    penLogLik2 l0 lam s1 s2 b1 b2 <= 2 * l0 := by
  unfold penLogLik2
  exact Int.sub_le_self (2 * l0) (penQuad2_nonneg hl hs1 hs2)

theorem penQuad2_zero_lam (s1 s2 b1 b2 : Int) : penQuad2 0 s1 s2 b1 b2 = 0 := by
  unfold penQuad2
  exact Int.zero_mul _

theorem penQuad2_zero_beta (lam s1 s2 : Int) : penQuad2 lam s1 s2 0 0 = 0 := by
  unfold penQuad2
  rw [Int.mul_zero 0, Int.mul_zero s1, Int.mul_zero s2, Int.add_zero, Int.mul_zero]

theorem penLogLik2_zero_lam (l0 s1 s2 b1 b2 : Int) :
    penLogLik2 l0 0 s1 s2 b1 b2 = 2 * l0 := by
  unfold penLogLik2
  rw [penQuad2_zero_lam, Int.sub_zero]

theorem penLogLik2_zero_beta (l0 lam s1 s2 : Int) :
    penLogLik2 l0 lam s1 s2 0 0 = 2 * l0 := by
  unfold penLogLik2
  rw [penQuad2_zero_beta, Int.sub_zero]

theorem penQuad2_even (lam s1 s2 b1 b2 : Int) :
    penQuad2 lam s1 s2 (-b1) (-b2) = penQuad2 lam s1 s2 b1 b2 := by
  unfold penQuad2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem penQuad2_mono_lam {l1 l2 s1 s2 b1 b2 : Int}
    (hs1 : 0 <= s1) (hs2 : 0 <= s2) (hl : l1 <= l2) :
    penQuad2 l1 s1 s2 b1 b2 <= penQuad2 l2 s1 s2 b1 b2 := by
  unfold penQuad2
  have hb := Int.add_nonneg (Int.mul_nonneg hs1 (bg_sq_nonneg b1)) (Int.mul_nonneg hs2 (bg_sq_nonneg b2))
  exact Int.mul_le_mul_of_nonneg_right hl hb

theorem penLogLik2_anti_lam {l0 a1 a2 s1 s2 b1 b2 : Int}
    (hs1 : 0 <= s1) (hs2 : 0 <= s2) (ha : a1 <= a2) :
    penLogLik2 l0 a2 s1 s2 b1 b2 <= penLogLik2 l0 a1 s1 s2 b1 b2 := by
  unfold penLogLik2
  exact Int.sub_le_sub_left (penQuad2_mono_lam hs1 hs2 ha) (2 * l0)

theorem penLogLik2_mono_lik {x1 x2 lam s1 s2 b1 b2 : Int} (hx : x1 <= x2) :
    penLogLik2 x1 lam s1 s2 b1 b2 <= penLogLik2 x2 lam s1 s2 b1 b2 := by
  unfold penLogLik2
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hx (by decide)) _

theorem penQuad2_scale_beta (k lam s1 s2 b1 b2 : Int) :
    penQuad2 lam s1 s2 (k * b1) (k * b2) = k * k * penQuad2 lam s1 s2 b1 b2 := by
  unfold penQuad2
  have hf : forall b : Int, (k * b) * (k * b) = k * k * (b * b) := by
    intro b
    rw [Int.mul_assoc k b (k * b), Int.mul_comm b (k * b), Int.mul_assoc k b b, <- Int.mul_assoc k k (b * b)]
  rw [hf b1, hf b2]
  rw [<- Int.mul_assoc s1 (k * k) (b1 * b1), Int.mul_comm s1 (k * k), Int.mul_assoc (k * k) s1 (b1 * b1)]
  rw [<- Int.mul_assoc s2 (k * k) (b2 * b2), Int.mul_comm s2 (k * k), Int.mul_assoc (k * k) s2 (b2 * b2)]
  rw [<- Int.mul_add (k * k) _ _]
  rw [<- Int.mul_assoc lam (k * k) _, Int.mul_comm lam (k * k), Int.mul_assoc (k * k) lam _]

theorem blockSum3_split1 (l1 l2 l3 : Int) : l1 + leaveOut1 l1 l2 l3 = blockSum3 l1 l2 l3 := by
  unfold leaveOut1 blockSum3
  exact (Int.add_assoc l1 l2 l3).symm

theorem blockSum3_perm12 (l1 l2 l3 : Int) : blockSum3 l2 l1 l3 = blockSum3 l1 l2 l3 := by
  unfold blockSum3
  rw [Int.add_comm l2 l1]

theorem blockSum3_sub_fold1 (l1 l2 l3 : Int) : blockSum3 l1 l2 l3 - l1 = leaveOut1 l1 l2 l3 := by
  rw [<- blockSum3_split1, Int.add_comm l1 (leaveOut1 l1 l2 l3), Int.add_sub_cancel]

theorem blockSum3_mono {a1 a2 b1 b2 c1 c2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) (hc : c1 <= c2) :
    blockSum3 a1 b1 c1 <= blockSum3 a2 b2 c2 := by
  unfold blockSum3
  exact Int.add_le_add (Int.add_le_add ha hb) hc

theorem blockSum3_scale (k l1 l2 l3 : Int) :
    blockSum3 (k * l1) (k * l2) (k * l3) = k * blockSum3 l1 l2 l3 := by
  unfold blockSum3
  rw [<- Int.mul_add k l1 l2, <- Int.mul_add k (l1 + l2) l3]

theorem leaveOut1_nonpos {l1 l2 l3 : Int} (h2 : l2 <= 0) (h3 : l3 <= 0) :
    leaveOut1 l1 l2 l3 <= 0 := by
  unfold leaveOut1
  have h := Int.add_le_add h2 h3
  rw [Int.add_zero] at h
  exact h

theorem blockSum3_le_leaveOut1 {l1 l2 l3 : Int} (h1 : l1 <= 0) :
    blockSum3 l1 l2 l3 <= leaveOut1 l1 l2 l3 := by
  rw [<- blockSum3_split1]
  have h := Int.add_le_add_right h1 (leaveOut1 l1 l2 l3)
  rw [Int.zero_add] at h
  exact h

theorem penLogLik2_add_quad (l0 lam s1 s2 b1 b2 : Int) :
    penLogLik2 l0 lam s1 s2 b1 b2 + penQuad2 lam s1 s2 b1 b2 = 2 * l0 := by
  unfold penLogLik2
  exact Int.sub_add_cancel (2 * l0) (penQuad2 lam s1 s2 b1 b2)

end BlockedGevPenalizedLik
