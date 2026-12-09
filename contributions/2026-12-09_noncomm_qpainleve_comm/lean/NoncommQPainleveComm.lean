/-
  arXiv:2612.10797 — Non-Commutative Sixth q-Painleve Weyl Commutator & Shift Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NoncommQPainleveComm

def qCommGap (f g kappa : Int) : Int := f * g - kappa * (g * f)

def baecklundShift (f c : Int) : Int := f * c

def weylRatioGap (lhs rhs : Int) : Int := lhs - rhs

def adjDist (i j : Int) : Int := i - j

theorem qCommGap_commutative (f g : Int) : qCommGap f g 1 = 0 := by
  unfold qCommGap
  rw [Int.one_mul, Int.mul_comm f g, Int.sub_self]

theorem qCommGap_anticommutative (f : Int) : qCommGap f 0 (-1) = 0 := by
  unfold qCommGap
  rw [Int.mul_zero, Int.zero_mul, Int.mul_zero, Int.sub_self]

theorem qCommGap_zero_left (g kappa : Int) : qCommGap 0 g kappa = 0 := by
  unfold qCommGap
  rw [Int.zero_mul, Int.mul_zero, Int.mul_zero, Int.sub_self]

theorem qCommGap_zero_right (f kappa : Int) : qCommGap f 0 kappa = 0 := by
  unfold qCommGap
  rw [Int.mul_zero, Int.zero_mul, Int.mul_zero, Int.sub_self]

theorem qCommGap_scale_left (m f g kappa : Int) :
    qCommGap (m * f) g kappa = m * qCommGap f g kappa := by
  unfold qCommGap
  rw [<- Int.mul_assoc g m f, Int.mul_comm g m, Int.mul_assoc m g f]
  rw [<- Int.mul_assoc kappa m (g * f), Int.mul_comm kappa m, Int.mul_assoc m kappa (g * f)]
  rw [Int.mul_assoc m f g, <- Int.mul_sub m (f * g) (kappa * (g * f))]

theorem qCommGap_central_scale (c d f g kappa : Int) (hc : qCommGap f g kappa = 0) :
    qCommGap (c * f) (d * g) kappa = 0 := by
  unfold qCommGap at hc
  unfold qCommGap
  have hfg : f * g = kappa * (g * f) := by
    have hh := congrArg (fun x => x + kappa * (g * f)) hc
    rw [Int.zero_add, Int.sub_add_cancel] at hh
    exact hh
  have h1 : (c * f) * (d * g) = (c * d) * (f * g) := by
    rw [Int.mul_assoc c f (d * g), Int.mul_comm f (d * g), Int.mul_assoc d g f, Int.mul_comm g f]
    rw [<- Int.mul_assoc c d (f * g)]
  have h2 : (d * g) * (c * f) = (c * d) * (g * f) := by
    rw [Int.mul_assoc d g (c * f), Int.mul_comm g (c * f), Int.mul_assoc c f g, Int.mul_comm f g]
    rw [<- Int.mul_assoc d c (g * f), Int.mul_comm d c]
  rw [h1, h2, hfg, <- Int.mul_assoc kappa (c * d) (g * f), Int.mul_comm kappa (c * d)]
  rw [Int.mul_assoc (c * d) kappa (g * f), Int.sub_self]

theorem baecklundShift_unit (f : Int) : baecklundShift f 1 = f := Int.mul_one f

theorem baecklundShift_zero (c : Int) : baecklundShift 0 c = 0 := Int.zero_mul c

theorem baecklundShift_comp (f c1 c2 : Int) :
    baecklundShift (baecklundShift f c1) c2 = baecklundShift f (c1 * c2) :=
  Int.mul_assoc f c1 c2

theorem baecklundShift_comm (f c : Int) : baecklundShift f c = baecklundShift c f :=
  Int.mul_comm f c

theorem baecklundShift_mono_f {f1 f2 c : Int} (hc : 0 <= c) (hf : f1 <= f2) :
    baecklundShift f1 c <= baecklundShift f2 c := Int.mul_le_mul_of_nonneg_right hf hc

theorem weylRatioGap_zero_of_eq {a b : Int} (h : a = b) : weylRatioGap a b = 0 := by
  unfold weylRatioGap
  rw [h, Int.sub_self]

theorem weylRatioGap_skew (a b : Int) : weylRatioGap a b = -weylRatioGap b a := by
  unfold weylRatioGap
  rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg b a, @Int.neg_add b (-a), Int.neg_neg, Int.add_comm (-b) a]

theorem weylRatioGap_scale (k a b : Int) :
    weylRatioGap (k * a) (k * b) = k * weylRatioGap a b := (Int.mul_sub k a b).symm

theorem adjDist_self (i : Int) : adjDist i i = 0 := Int.sub_self i

theorem adjDist_step_succ (i : Int) : adjDist (i + 1) i = 1 := by
  unfold adjDist
  rw [Int.add_comm i 1, @Int.sub_eq_add_neg (1 + i) i, Int.add_assoc 1 i (-i), Int.add_right_neg, Int.add_zero]

theorem adjDist_skew (i j : Int) : adjDist i j = -adjDist j i := weylRatioGap_skew i j

theorem adjDist_triangle (i j k : Int) : adjDist i k = adjDist i j + adjDist j k := by
  unfold adjDist
  rw [@Int.sub_eq_add_neg i k, @Int.sub_eq_add_neg i j, @Int.sub_eq_add_neg j k]
  rw [Int.add_assoc i (-j) (j + -k), <- Int.add_assoc (-j) j (-k), Int.add_left_neg, Int.zero_add]

theorem qCommGap_symm_mul (f g : Int) : f * g - g * f = 0 := by
  rw [Int.mul_comm f g, Int.sub_self]

theorem qCommGap_anti_shift (f g kappa : Int) : qCommGap (-f) (-g) kappa = qCommGap f g kappa := by
  unfold qCommGap
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

end NoncommQPainleveComm
