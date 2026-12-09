/-
  arXiv:2612.10859 — Cone-Constrained Prediction Recovery & Irreducible Regret Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DflConeRegretBound

def regretDot (c1 c2 zHat1 zHat2 zStar1 zStar2 : Int) : Int :=
  c1 * (zHat1 - zStar1) + c2 * (zHat2 - zStar2)

def chordSq2 (dz1 dz2 : Int) : Int := dz1 * dz1 + dz2 * dz2

def projDist2 (r1 r2 : Int) : Int := r1 * r1 + r2 * r2

def irrRegretGap (mIrr dSq reg : Int) : Int := 2 * mIrr * dSq - reg * reg

theorem dfl_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem chordSq2_nonneg (dz1 dz2 : Int) : 0 <= chordSq2 dz1 dz2 :=
  Int.add_nonneg (dfl_sq_nonneg dz1) (dfl_sq_nonneg dz2)

theorem chordSq2_zero : chordSq2 0 0 = 0 := rfl

theorem chordSq2_symm (dz1 dz2 : Int) : chordSq2 dz1 dz2 = chordSq2 dz2 dz1 :=
  Int.add_comm (dz1 * dz1) (dz2 * dz2)

theorem chordSq2_neg (dz1 dz2 : Int) : chordSq2 (-dz1) (-dz2) = chordSq2 dz1 dz2 := by
  unfold chordSq2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem chordSq2_scale (k dz1 dz2 : Int) :
    chordSq2 (k * dz1) (k * dz2) = k * k * chordSq2 dz1 dz2 := by
  unfold chordSq2
  have hf : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf dz1, hf dz2, <- Int.mul_add (k * k) (dz1 * dz1) (dz2 * dz2)]

theorem projDist2_nonneg (r1 r2 : Int) : 0 <= projDist2 r1 r2 :=
  Int.add_nonneg (dfl_sq_nonneg r1) (dfl_sq_nonneg r2)

theorem projDist2_zero : projDist2 0 0 = 0 := rfl

theorem regretDot_zero_opt (c1 c2 z1 z2 : Int) : regretDot c1 c2 z1 z2 z1 z2 = 0 := by
  unfold regretDot
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem regretDot_swap (c1 c2 a1 a2 b1 b2 : Int) :
    regretDot c1 c2 a1 a2 b1 b2 = -regretDot c1 c2 b1 b2 a1 a2 := by
  unfold regretDot
  have hn : forall u v : Int, u - v = -(v - u) := by
    intro u v
    rw [@Int.sub_eq_add_neg u v, @Int.sub_eq_add_neg v u, @Int.neg_add v (-u), Int.neg_neg, Int.add_comm (-v) u]
  rw [hn a1 b1, hn a2 b2, Int.mul_neg, Int.mul_neg, <- @Int.neg_add (c1 * (b1 - a1)) (c2 * (b2 - a2))]

theorem regretDot_scale_c (k c1 c2 zH1 zH2 zS1 zS2 : Int) :
    regretDot (k * c1) (k * c2) zH1 zH2 zS1 zS2 = k * regretDot c1 c2 zH1 zH2 zS1 zS2 := by
  unfold regretDot
  rw [Int.mul_assoc k c1 _, Int.mul_assoc k c2 _, <- Int.mul_add k]

theorem regretDot_nonneg_of_terms {c1 c2 zH1 zH2 zS1 zS2 : Int}
    (h1 : 0 <= c1 * (zH1 - zS1)) (h2 : 0 <= c2 * (zH2 - zS2)) :
    0 <= regretDot c1 c2 zH1 zH2 zS1 zS2 :=
  Int.add_nonneg h1 h2

theorem cauchy_lagrange_id (a1 a2 b1 b2 : Int) :
    (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) - (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
    (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
  have h4 : forall p q : Int, (p * p) * (q * q) = (p * q) * (p * q) := by
    intro p q
    rw [Int.mul_assoc p p (q * q), Int.mul_comm p (q * q), Int.mul_assoc q q p, Int.mul_comm q p]
    rw [<- Int.mul_assoc p q (p * q)]
  have hL : (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) =
      (a1 * b1) * (a1 * b1) + (a1 * b2) * (a1 * b2) + (a2 * b1) * (a2 * b1) + (a2 * b2) * (a2 * b2) := by
    rw [Int.add_mul (a1 * a1) (a2 * a2) (b1 * b1 + b2 * b2)]
    rw [Int.mul_add (a1 * a1) (b1 * b1) (b2 * b2), Int.mul_add (a2 * a2) (b1 * b1) (b2 * b2)]
    rw [h4 a1 b1, h4 a1 b2, h4 a2 b1, h4 a2 b2]
    rw [<- Int.add_assoc ((a1 * b1) * (a1 * b1) + (a1 * b2) * (a1 * b2)) ((a2 * b1) * (a2 * b1)) ((a2 * b2) * (a2 * b2))]
  have hP : (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
      (a1 * b1) * (a1 * b1) + (a2 * b2) * (a2 * b2) + 2 * ((a1 * b1) * (a2 * b2)) := by
    rw [Int.add_mul (a1 * b1) (a2 * b2) (a1 * b1 + a2 * b2)]
    rw [Int.mul_add (a1 * b1) (a1 * b1) (a2 * b2), Int.mul_add (a2 * b2) (a1 * b1) (a2 * b2)]
    rw [Int.mul_comm (a2 * b2) (a1 * b1), Int.add_assoc ((a1 * b1) * (a1 * b1)) ((a1 * b1) * (a2 * b2)) _]
    rw [<- Int.add_assoc ((a1 * b1) * (a2 * b2)) ((a1 * b1) * (a2 * b2)) ((a2 * b2) * (a2 * b2))]
    rw [Int.add_comm ((a1 * b1) * (a2 * b2) + (a1 * b1) * (a2 * b2)) ((a2 * b2) * (a2 * b2))]
    rw [<- Int.add_assoc ((a1 * b1) * (a1 * b1)) ((a2 * b2) * (a2 * b2)) ((a1 * b1) * (a2 * b2) + (a1 * b1) * (a2 * b2))]
    rw [<- Int.two_mul ((a1 * b1) * (a2 * b2))]
  have hR : (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) =
      (a1 * b2) * (a1 * b2) + (a2 * b1) * (a2 * b1) - 2 * ((a1 * b2) * (a2 * b1)) := by
    rw [Int.sub_mul (a1 * b2) (a2 * b1) (a1 * b2 - a2 * b1)]
    rw [Int.mul_sub (a1 * b2) (a1 * b2) (a2 * b1), Int.mul_sub (a2 * b1) (a1 * b2) (a2 * b1)]
    rw [Int.mul_comm (a2 * b1) (a1 * b2)]
    rw [@Int.sub_eq_add_neg ((a1 * b2) * (a1 * b2)) ((a1 * b2) * (a2 * b1))]
    rw [@Int.sub_eq_add_neg ((a1 * b2) * (a2 * b1)) ((a2 * b1) * (a2 * b1))]
    rw [@Int.sub_eq_add_neg (_ + -_) (_ + -_), @Int.neg_add _ (-((a2 * b1) * (a2 * b1))), Int.neg_neg]
    rw [Int.add_assoc ((a1 * b2) * (a1 * b2)) (-((a1 * b2) * (a2 * b1))) _]
    rw [<- Int.add_assoc (-((a1 * b2) * (a2 * b1))) (-((a1 * b2) * (a2 * b1))) ((a2 * b1) * (a2 * b1))]
    rw [Int.add_comm (-((a1 * b2) * (a2 * b1)) + -((a1 * b2) * (a2 * b1))) ((a2 * b1) * (a2 * b1))]
    rw [<- Int.add_assoc ((a1 * b2) * (a1 * b2)) ((a2 * b1) * (a2 * b1)) _]
    rw [<- @Int.neg_add ((a1 * b2) * (a2 * b1)) ((a1 * b2) * (a2 * b1)), <- Int.two_mul ((a1 * b2) * (a2 * b1))]
    rw [<- @Int.sub_eq_add_neg ((a1 * b2) * (a1 * b2) + (a2 * b1) * (a2 * b1)) (2 * ((a1 * b2) * (a2 * b1)))]
  have hcross : (a1 * b1) * (a2 * b2) = (a1 * b2) * (a2 * b1) := by
    rw [Int.mul_assoc a1 b1 (a2 * b2), Int.mul_comm b1 (a2 * b2), Int.mul_assoc a2 b2 b1]
    rw [Int.mul_comm a2 (b2 * b1), Int.mul_assoc b2 b1 a2, Int.mul_comm b1 a2]
    rw [<- Int.mul_assoc a1 b2 (a2 * b1)]
  rw [hL, hP, hR, hcross]
  have hcancel : forall X Y E : Int, (X + Y) - (X + E) = Y - E := by
    intro X Y E
    rw [@Int.sub_eq_add_neg (X + Y) (X + E), @Int.neg_add X E]
    rw [Int.add_assoc X Y (-X + -E), Int.add_comm Y (-X + -E)]
    rw [<- Int.add_assoc X (-X + -E) Y, <- Int.add_assoc X (-X) (-E)]
    rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-E) Y, <- @Int.sub_eq_add_neg Y E]
  have hgrp : forall A B C D : Int, A + C + D + B = (A + B) + (C + D) := by
    intro A B C D
    rw [Int.add_assoc A C D, Int.add_assoc A (C + D) B, Int.add_comm (C + D) B, <- Int.add_assoc A B (C + D)]
  rw [hgrp, hcancel]

theorem cauchy_dot2_bound (a1 a2 b1 b2 : Int) :
    (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) <= (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) := by
  apply Int.le_of_sub_nonneg
  rw [cauchy_lagrange_id]
  exact dfl_sq_nonneg (a1 * b2 - a2 * b1)

theorem irrRegretGap_nonneg {mIrr dSq reg : Int} (h : reg * reg <= 2 * mIrr * dSq) :
    0 <= irrRegretGap mIrr dSq reg :=
  Int.sub_nonneg_of_le h

theorem irrRegretGap_mono_m {m1 m2 dSq reg : Int} (hd : 0 <= dSq) (hm : m1 <= m2) :
    irrRegretGap m1 dSq reg <= irrRegretGap m2 dSq reg := by
  unfold irrRegretGap
  have h1 := Int.mul_le_mul_of_nonneg_left hm (by decide : (0 : Int) <= 2)
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right h1 hd) (reg * reg)

theorem irrRegretGap_mono_d {mIrr d1 d2 reg : Int} (hm : 0 <= mIrr) (hd : d1 <= d2) :
    irrRegretGap mIrr d1 reg <= irrRegretGap mIrr d2 reg := by
  unfold irrRegretGap
  have h2m : 0 <= 2 * mIrr := Int.mul_nonneg (by decide : (0 : Int) <= 2) hm
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hd h2m) (reg * reg)

theorem regret_zero_of_irr_zero {dSq reg : Int} (h : 0 <= irrRegretGap 0 dSq reg) :
    reg = 0 := by
  unfold irrRegretGap at h
  rw [Int.mul_zero, Int.zero_mul, Int.zero_sub] at h
  have hsq : reg * reg <= 0 := by
    have hn := Int.neg_le_neg h
    rw [Int.neg_zero, Int.neg_neg] at hn
    exact hn
  have hge := dfl_sq_nonneg reg
  have h0 : reg * reg = 0 := Int.le_antisymm hsq hge
  match reg with
  | Int.ofNat 0 => rfl
  | Int.ofNat (n + 1) => exact False.elim (by cases h0)
  | Int.negSucc n => exact False.elim (by cases h0)

theorem oracle_split_proj {mIrr extra : Int} (h : 0 <= extra) : mIrr <= mIrr + extra := by
  have ha := Int.add_le_add_left h mIrr
  rw [Int.add_zero] at ha
  exact ha

theorem irrRegretGap_scale_c (k mIrr dSq reg : Int) :
    irrRegretGap (k * k * mIrr) dSq (k * reg) = k * k * irrRegretGap mIrr dSq reg := by
  unfold irrRegretGap
  have hf1 : 2 * (k * k * mIrr) * dSq = k * k * (2 * mIrr * dSq) := by
    rw [<- Int.mul_assoc 2 (k * k) mIrr, Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 mIrr]
    rw [Int.mul_assoc (k * k) (2 * mIrr) dSq]
  have hf2 : (k * reg) * (k * reg) = k * k * (reg * reg) := by
    rw [Int.mul_assoc k reg (k * reg), Int.mul_comm reg (k * reg), Int.mul_assoc k reg reg, <- Int.mul_assoc k k (reg * reg)]
  rw [hf1, hf2, <- Int.mul_sub (k * k) (2 * mIrr * dSq) (reg * reg)]

end DflConeRegretBound
