/-
  arXiv:2612.10860 — Generalized Optimum Filter Chi2 Decomposition & Fisher MLE Peak Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace OptFilterPulseChi2

def wSq2 (w1 w2 x1 x2 : Int) : Int := w1 * (x1 * x1) + w2 * (x2 * x2)

def wDot2 (w1 w2 x1 x2 y1 y2 : Int) : Int := w1 * (x1 * y1) + w2 * (x2 * y2)

def chi2Amp (w1 w2 d1 d2 s1 s2 a : Int) : Int := wSq2 w1 w2 (d1 - a * s1) (d2 - a * s2)

def negLlh2 (dd ds ss a : Int) : Int := dd - 2 * a * ds + a * a * ss

theorem of_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem wSq2_nonneg {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) (x1 x2 : Int) :
    0 <= wSq2 w1 w2 x1 x2 :=
  Int.add_nonneg (Int.mul_nonneg h1 (of_sq_nonneg x1)) (Int.mul_nonneg h2 (of_sq_nonneg x2))

theorem wSq2_zero (w1 w2 : Int) : wSq2 w1 w2 0 0 = 0 := by
  unfold wSq2
  have hz : (0 : Int) * 0 = 0 := rfl
  rw [hz, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem wSq2_even (w1 w2 x1 x2 : Int) : wSq2 w1 w2 (-x1) (-x2) = wSq2 w1 w2 x1 x2 := by
  unfold wSq2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem wSq2_comm (w1 w2 x1 x2 : Int) : wSq2 w2 w1 x2 x1 = wSq2 w1 w2 x1 x2 :=
  Int.add_comm (w2 * (x2 * x2)) (w1 * (x1 * x1))

theorem wSq2_scale_vec (k w1 w2 x1 x2 : Int) :
    wSq2 w1 w2 (k * x1) (k * x2) = k * k * wSq2 w1 w2 x1 x2 := by
  unfold wSq2
  have hf : forall w x : Int, w * ((k * x) * (k * x)) = (k * k) * (w * (x * x)) := by
    intro w x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
    rw [<- Int.mul_assoc w (k * k) (x * x), Int.mul_comm w (k * k), Int.mul_assoc (k * k) w (x * x)]
  rw [hf w1 x1, hf w2 x2, <- Int.mul_add (k * k) (w1 * (x1 * x1)) (w2 * (x2 * x2))]

theorem wDot2_self (w1 w2 x1 x2 : Int) : wDot2 w1 w2 x1 x2 x1 x2 = wSq2 w1 w2 x1 x2 := rfl

theorem wDot2_comm (w1 w2 x1 x2 y1 y2 : Int) :
    wDot2 w1 w2 y1 y2 x1 x2 = wDot2 w1 w2 x1 x2 y1 y2 := by
  unfold wDot2
  rw [Int.mul_comm y1 x1, Int.mul_comm y2 x2]

theorem wDot2_zero_left (w1 w2 y1 y2 : Int) : wDot2 w1 w2 0 0 y1 y2 = 0 := by
  unfold wDot2
  rw [Int.zero_mul, Int.zero_mul, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem wDot2_scale_left (k w1 w2 x1 x2 y1 y2 : Int) :
    wDot2 w1 w2 (k * x1) (k * x2) y1 y2 = k * wDot2 w1 w2 x1 x2 y1 y2 := by
  unfold wDot2
  have hf : forall w x y : Int, w * ((k * x) * y) = k * (w * (x * y)) := by
    intro w x y
    rw [Int.mul_assoc k x y, <- Int.mul_assoc w k (x * y), Int.mul_comm w k, Int.mul_assoc k w (x * y)]
  rw [hf w1 x1 y1, hf w2 x2 y2, <- Int.mul_add k (w1 * (x1 * y1)) (w2 * (x2 * y2))]

theorem chi2Amp_nonneg {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) (d1 d2 s1 s2 a : Int) :
    0 <= chi2Amp w1 w2 d1 d2 s1 s2 a :=
  wSq2_nonneg h1 h2 (d1 - a * s1) (d2 - a * s2)

theorem chi2Amp_exact_pulse (w1 w2 s1 s2 a : Int) :
    chi2Amp w1 w2 (a * s1) (a * s2) s1 s2 a = 0 := by
  unfold chi2Amp
  rw [Int.sub_self, Int.sub_self]
  exact wSq2_zero w1 w2

theorem chi2Amp_zero_amp (w1 w2 d1 d2 s1 s2 : Int) :
    chi2Amp w1 w2 d1 d2 s1 s2 0 = wSq2 w1 w2 d1 d2 := by
  unfold chi2Amp
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero, Int.sub_zero]

theorem chi2Amp_pythagoras {w1 w2 d1 d2 s1 s2 aHat a : Int}
    (hort : wDot2 w1 w2 (d1 - aHat * s1) (d2 - aHat * s2) s1 s2 = 0) :
    chi2Amp w1 w2 d1 d2 s1 s2 a =
    chi2Amp w1 w2 d1 d2 s1 s2 aHat + (a - aHat) * (a - aHat) * wSq2 w1 w2 s1 s2 := by
  unfold chi2Amp wSq2
  unfold wDot2 at hort
  have sub_chain : forall X Y Z : Int, (X - Y) - (Y - Z) = (X + Z) - (Y + Y) := by
    intro X Y Z
    rw [@Int.sub_eq_add_neg X Y, @Int.sub_eq_add_neg Y Z, @Int.sub_eq_add_neg (X + -Y) (Y + -Z), @Int.neg_add Y (-Z), Int.neg_neg]
    rw [Int.add_assoc X (-Y) (-Y + Z), <- Int.add_assoc (-Y) (-Y) Z, Int.add_comm (-Y + -Y) Z]
    rw [<- Int.add_assoc X Z (-Y + -Y), <- @Int.neg_add Y Y, <- @Int.sub_eq_add_neg (X + Z) (Y + Y)]
  have sub_sum : forall x1 y1 x2 y2 : Int, (x1 - y1) + (x2 - y2) = (x1 + x2) - (y1 + y2) := by
    intro x1 y1 x2 y2
    rw [@Int.sub_eq_add_neg x1 y1, @Int.sub_eq_add_neg x2 y2, @Int.sub_eq_add_neg (x1 + x2) (y1 + y2), @Int.neg_add y1 y2]
    rw [Int.add_assoc x1 (-y1) (x2 + -y2), Int.add_comm (-y1) (x2 + -y2), Int.add_assoc x2 (-y2) (-y1)]
    rw [Int.add_comm (-y2) (-y1), <- Int.add_assoc x1 x2 (-y1 + -y2)]
  have hsp : forall d s : Int,
      (d - a * s) * (d - a * s) = (d - aHat * s) * (d - aHat * s) + (a - aHat) * (a - aHat) * (s * s) - 2 * (a - aHat) * ((d - aHat * s) * s) := by
    intro d s
    have hd : d - a * s = (d - aHat * s) - (a - aHat) * s := by
      rw [Int.sub_mul a aHat s]
      rw [@Int.sub_eq_add_neg d (a * s), @Int.sub_eq_add_neg (d - aHat * s) (a * s - aHat * s)]
      rw [@Int.sub_eq_add_neg d (aHat * s), @Int.sub_eq_add_neg (a * s) (aHat * s)]
      rw [@Int.neg_add (a * s) (-(aHat * s)), Int.neg_neg]
      rw [Int.add_assoc d (-(aHat * s)) (-(a * s) + aHat * s)]
      rw [Int.add_comm (-(aHat * s)) (-(a * s) + aHat * s), Int.add_assoc (-(a * s)) (aHat * s) (-(aHat * s))]
      rw [Int.add_right_neg, Int.add_zero]
    rw [hd, Int.sub_mul (d - aHat * s) ((a - aHat) * s) ((d - aHat * s) - (a - aHat) * s)]
    rw [Int.mul_sub (d - aHat * s) (d - aHat * s) ((a - aHat) * s), Int.mul_sub ((a - aHat) * s) (d - aHat * s) ((a - aHat) * s)]
    rw [Int.mul_comm ((a - aHat) * s) (d - aHat * s), sub_chain]
    have hf : ((a - aHat) * s) * ((a - aHat) * s) = (a - aHat) * (a - aHat) * (s * s) := by
      rw [Int.mul_assoc (a - aHat) s ((a - aHat) * s), Int.mul_comm s ((a - aHat) * s)]
      rw [Int.mul_assoc (a - aHat) s s, <- Int.mul_assoc (a - aHat) (a - aHat) (s * s)]
    have hc : (d - aHat * s) * ((a - aHat) * s) + (d - aHat * s) * ((a - aHat) * s) = 2 * (a - aHat) * ((d - aHat * s) * s) := by
      rw [Int.two_mul (a - aHat), Int.add_mul (a - aHat) (a - aHat) ((d - aHat * s) * s)]
      have h1 : (a - aHat) * ((d - aHat * s) * s) = (d - aHat * s) * ((a - aHat) * s) := by
        rw [Int.mul_comm (d - aHat * s) s, <- Int.mul_assoc (a - aHat) s (d - aHat * s)]
        rw [Int.mul_comm ((a - aHat) * s) (d - aHat * s)]
      rw [h1]
    rw [hf, hc]
  rw [hsp d1 s1, hsp d2 s2]
  rw [Int.mul_sub w1 _ _, Int.mul_sub w2 _ _, sub_sum]
  rw [Int.mul_add w1 _ _, Int.mul_add w2 _ _]
  have hc1 : w1 * (2 * (a - aHat) * ((d1 - aHat * s1) * s1)) = 2 * (a - aHat) * (w1 * ((d1 - aHat * s1) * s1)) := by
    rw [<- Int.mul_assoc w1 (2 * (a - aHat)) ((d1 - aHat * s1) * s1), Int.mul_comm w1 (2 * (a - aHat)), Int.mul_assoc (2 * (a - aHat)) w1 ((d1 - aHat * s1) * s1)]
  have hc2 : w2 * (2 * (a - aHat) * ((d2 - aHat * s2) * s2)) = 2 * (a - aHat) * (w2 * ((d2 - aHat * s2) * s2)) := by
    rw [<- Int.mul_assoc w2 (2 * (a - aHat)) ((d2 - aHat * s2) * s2), Int.mul_comm w2 (2 * (a - aHat)), Int.mul_assoc (2 * (a - aHat)) w2 ((d2 - aHat * s2) * s2)]
  rw [hc1, hc2, <- Int.mul_add (2 * (a - aHat)) (w1 * ((d1 - aHat * s1) * s1)) (w2 * ((d2 - aHat * s2) * s2)), hort, Int.mul_zero, Int.sub_zero]
  have hs1 : w1 * ((a - aHat) * (a - aHat) * (s1 * s1)) = (a - aHat) * (a - aHat) * (w1 * (s1 * s1)) := by
    rw [<- Int.mul_assoc w1 ((a - aHat) * (a - aHat)) (s1 * s1), Int.mul_comm w1 ((a - aHat) * (a - aHat)), Int.mul_assoc ((a - aHat) * (a - aHat)) w1 (s1 * s1)]
  have hs2 : w2 * ((a - aHat) * (a - aHat) * (s2 * s2)) = (a - aHat) * (a - aHat) * (w2 * (s2 * s2)) := by
    rw [<- Int.mul_assoc w2 ((a - aHat) * (a - aHat)) (s2 * s2), Int.mul_comm w2 ((a - aHat) * (a - aHat)), Int.mul_assoc ((a - aHat) * (a - aHat)) w2 (s2 * s2)]
  rw [hs1, hs2, Int.add_assoc (w1 * ((d1 - aHat * s1) * (d1 - aHat * s1))) _ _]
  rw [Int.add_comm ((a - aHat) * (a - aHat) * (w1 * (s1 * s1))) _]
  rw [Int.add_assoc (w2 * ((d2 - aHat * s2) * (d2 - aHat * s2))) _ _]
  rw [<- Int.mul_add ((a - aHat) * (a - aHat)) (w2 * (s2 * s2)) (w1 * (s1 * s1)), Int.add_comm (w2 * (s2 * s2)) (w1 * (s1 * s1))]
  rw [<- Int.add_assoc (w1 * ((d1 - aHat * s1) * (d1 - aHat * s1))) (w2 * ((d2 - aHat * s2) * (d2 - aHat * s2))) _]

theorem chi2Amp_ge_mle {w1 w2 d1 d2 s1 s2 aHat a : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2)
    (hort : wDot2 w1 w2 (d1 - aHat * s1) (d2 - aHat * s2) s1 s2 = 0) :
    chi2Amp w1 w2 d1 d2 s1 s2 aHat <= chi2Amp w1 w2 d1 d2 s1 s2 a := by
  have hpy := @chi2Amp_pythagoras w1 w2 d1 d2 s1 s2 aHat a hort
  rw [hpy]
  have hx := Int.mul_nonneg (of_sq_nonneg (a - aHat)) (wSq2_nonneg hw1 hw2 s1 s2)
  have ha := Int.add_le_add_left hx (chi2Amp w1 w2 d1 d2 s1 s2 aHat)
  rw [Int.add_zero] at ha
  exact ha

theorem negLlh2_zero_amp (dd ds ss : Int) : negLlh2 dd ds ss 0 = dd := by
  unfold negLlh2
  rw [Int.mul_zero, Int.zero_mul, Int.sub_zero, Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem negLlh2_zero_sig (dd ds a : Int) : negLlh2 dd ds 0 a = dd - 2 * a * ds := by
  unfold negLlh2
  rw [Int.mul_zero, Int.add_zero]

theorem negLlh2_mono_dd {d1 d2 ds ss a : Int} (h : d1 <= d2) :
    negLlh2 d1 ds ss a <= negLlh2 d2 ds ss a :=
  Int.add_le_add_right (Int.sub_le_sub_right h (2 * a * ds)) (a * a * ss)

theorem negLlh2_mono_ss {dd ds s1 s2 a : Int} (h : s1 <= s2) :
    negLlh2 dd ds s1 a <= negLlh2 dd ds s2 a :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (of_sq_nonneg a)) (dd - 2 * a * ds)

theorem chi2Amp_scale_d (k w1 w2 d1 d2 s1 s2 a : Int) :
    chi2Amp w1 w2 (k * d1) (k * d2) s1 s2 (k * a) = k * k * chi2Amp w1 w2 d1 d2 s1 s2 a := by
  unfold chi2Amp
  rw [Int.mul_assoc k a s1, Int.mul_assoc k a s2]
  have hk : forall d s : Int, k * d - k * (a * s) = k * (d - a * s) := fun d s => (Int.mul_sub k d (a * s)).symm
  rw [hk d1 s1, hk d2 s2]
  exact wSq2_scale_vec k w1 w2 (d1 - a * s1) (d2 - a * s2)

end OptFilterPulseChi2
