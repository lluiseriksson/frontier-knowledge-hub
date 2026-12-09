/-
  arXiv:2612.10906 — Watson-Crick Born-Oppenheimer Harmonic Hessian & PSD Stability Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace WatsonCrickHarmonicHessian

def harmPot2 (v0 h1 h2 d1 d2 : Int) : Int :=
  v0 + (h1 * (d1 * d1) + h2 * (d2 * d2))

def hess2Quad (a b c x y : Int) : Int :=
  a * (x * x) + 2 * (b * (x * y)) + c * (y * y)

def hessDet (a b c : Int) : Int := a * c - b * b

def zpeSum2 (w1 w2 : Int) : Int := w1 + w2

theorem wc_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem harmPot2_ge_eq {v0 h1 h2 : Int} (hh1 : 0 <= h1) (hh2 : 0 <= h2) (d1 d2 : Int) :
    v0 <= harmPot2 v0 h1 h2 d1 d2 := by
  unfold harmPot2
  have hq := Int.add_nonneg (Int.mul_nonneg hh1 (wc_sq_nonneg d1)) (Int.mul_nonneg hh2 (wc_sq_nonneg d2))
  have ha := Int.add_le_add_left hq v0
  rw [Int.add_zero] at ha
  exact ha

theorem harmPot2_at_eq (v0 h1 h2 : Int) : harmPot2 v0 h1 h2 0 0 = v0 := by
  unfold harmPot2
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem harmPot2_even (v0 h1 h2 d1 d2 : Int) :
    harmPot2 v0 h1 h2 (-d1) (-d2) = harmPot2 v0 h1 h2 d1 d2 := by
  unfold harmPot2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem harmPot2_scale_disp (v0 h1 h2 k d1 d2 : Int) :
    harmPot2 v0 h1 h2 (k * d1) (k * d2) - v0 =
    k * k * (harmPot2 v0 h1 h2 d1 d2 - v0) := by
  unfold harmPot2
  rw [Int.add_comm v0 (h1 * (k * d1 * (k * d1)) + h2 * (k * d2 * (k * d2))), Int.add_sub_cancel]
  rw [Int.add_comm v0 (h1 * (d1 * d1) + h2 * (d2 * d2)), Int.add_sub_cancel]
  have hf : forall d : Int, h1 * ((k * d) * (k * d)) = (k * k) * (h1 * (d * d)) := by
    intro d
    rw [Int.mul_assoc k d (k * d), Int.mul_comm d (k * d), Int.mul_assoc k d d, <- Int.mul_assoc k k (d * d)]
    rw [<- Int.mul_assoc h1 (k * k) (d * d), Int.mul_comm h1 (k * k), Int.mul_assoc (k * k) h1 (d * d)]
  have hf2 : h2 * ((k * d2) * (k * d2)) = (k * k) * (h2 * (d2 * d2)) := by
    rw [Int.mul_assoc k d2 (k * d2), Int.mul_comm d2 (k * d2), Int.mul_assoc k d2 d2, <- Int.mul_assoc k k (d2 * d2)]
    rw [<- Int.mul_assoc h2 (k * k) (d2 * d2), Int.mul_comm h2 (k * k), Int.mul_assoc (k * k) h2 (d2 * d2)]
  rw [hf d1, hf2, <- Int.mul_add (k * k) (h1 * (d1 * d1)) (h2 * (d2 * d2))]

theorem harmPot2_mono_h1 {v0 a1 a2 h2 : Int} (ha : a1 <= a2) (d1 d2 : Int) :
    harmPot2 v0 a1 h2 d1 d2 <= harmPot2 v0 a2 h2 d1 d2 := by
  unfold harmPot2
  exact Int.add_le_add_left (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right ha (wc_sq_nonneg d1)) (h2 * (d2 * d2))) v0

theorem harmPot2_shift_v0 (v0 s h1 h2 d1 d2 : Int) :
    harmPot2 (v0 + s) h1 h2 d1 d2 = harmPot2 v0 h1 h2 d1 d2 + s := by
  unfold harmPot2
  rw [Int.add_assoc v0 s (h1 * (d1 * d1) + h2 * (d2 * d2)), Int.add_comm s (h1 * (d1 * d1) + h2 * (d2 * d2))]
  rw [<- Int.add_assoc v0 (h1 * (d1 * d1) + h2 * (d2 * d2)) s]

theorem hess2Quad_complete_sq (a b c x y : Int) :
    a * hess2Quad a b c x y = (a * x + b * y) * (a * x + b * y) + hessDet a b c * (y * y) := by
  unfold hess2Quad hessDet
  rw [Int.mul_add a (a * (x * x) + 2 * (b * (x * y))) (c * (y * y))]
  rw [Int.mul_add a (a * (x * x)) (2 * (b * (x * y)))]
  rw [Int.add_mul (a * x) (b * y) (a * x + b * y), Int.mul_add (a * x) (a * x) (b * y), Int.mul_add (b * y) (a * x) (b * y)]
  rw [Int.sub_mul (a * c) (b * b) (y * y)]
  have hx : a * (a * (x * x)) = (a * x) * (a * x) := by
    rw [Int.mul_assoc a x (a * x), Int.mul_comm x (a * x), Int.mul_assoc a x x]
  have hy : (b * y) * (b * y) = (b * b) * (y * y) := by
    rw [Int.mul_assoc b y (b * y), Int.mul_comm y (b * y), Int.mul_assoc b y y, <- Int.mul_assoc b b (y * y)]
  have hxy : a * (2 * (b * (x * y))) = 2 * ((a * x) * (b * y)) := by
    rw [<- Int.mul_assoc a 2 (b * (x * y)), Int.mul_comm a 2, Int.mul_assoc 2 a (b * (x * y))]
    rw [Int.mul_assoc a x (b * y), <- Int.mul_assoc x b y, Int.mul_comm x b, Int.mul_assoc b x y, <- Int.mul_assoc a b (x * y)]
  have hxy2 : (a * x) * (b * y) + (b * y) * (a * x) = 2 * ((a * x) * (b * y)) := by
    rw [Int.mul_comm (b * y) (a * x), <- Int.two_mul ((a * x) * (b * y))]
  have hac : a * (c * (y * y)) = (a * c) * (y * y) := by
    rw [<- Int.mul_assoc a c (y * y)]
  rw [hx, hy, hxy, hac]
  rw [Int.add_assoc ((a * x) * (a * x)) ((a * x) * (b * y)) ((b * y) * (a * x) + (b * b) * (y * y))]
  rw [<- Int.add_assoc ((a * x) * (b * y)) ((b * y) * (a * x)) ((b * b) * (y * y)), hxy2]
  rw [<- Int.add_assoc ((a * x) * (a * x)) (2 * ((a * x) * (b * y))) ((b * b) * (y * y))]
  rw [Int.add_assoc ((a * x) * (a * x) + 2 * ((a * x) * (b * y))) ((b * b) * (y * y)) ((a * c) * (y * y) - (b * b) * (y * y))]
  rw [Int.add_comm ((b * b) * (y * y)) ((a * c) * (y * y) - (b * b) * (y * y))]
  rw [Int.sub_add_cancel ((a * c) * (y * y)) ((b * b) * (y * y))]

theorem hess2Quad_nonneg_psd {a b c x y : Int} (ha : 0 < a) (hdet : 0 <= hessDet a b c) :
    0 <= hess2Quad a b c x y := by
  have hscaled := Int.add_nonneg (wc_sq_nonneg (a * x + b * y)) (Int.mul_nonneg hdet (wc_sq_nonneg y))
  rw [<- hess2Quad_complete_sq a b c x y] at hscaled
  match hq : hess2Quad a b c x y with
  | Int.ofNat n => exact Int.ofNat_le.mpr (Nat.zero_le n)
  | Int.negSucc k =>
    rw [hq] at hscaled
    have hnk : (0 : Int) < -(Int.negSucc k) := by
      have he : -(Int.negSucc k) = Int.ofNat (k + 1) := rfl
      rw [he]
      exact Int.ofNat_lt.mpr (Nat.succ_pos k)
    have hp := Int.mul_pos ha hnk
    rw [Int.mul_neg] at hp
    have h2 := Int.add_lt_add_left hp (a * Int.negSucc k)
    rw [Int.add_right_neg, Int.add_zero] at h2
    exact False.elim (Int.lt_irrefl 0 (Int.lt_of_le_of_lt hscaled h2))

theorem hess2Quad_zero (a b c : Int) : hess2Quad a b c 0 0 = 0 := by
  unfold hess2Quad
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem hess2Quad_even (a b c x y : Int) : hess2Quad a b c (-x) (-y) = hess2Quad a b c x y := by
  unfold hess2Quad
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem hess2Quad_diag (a c x y : Int) : hess2Quad a 0 c x y = a * (x * x) + c * (y * y) := by
  unfold hess2Quad
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem hessDet_diag (a c : Int) : hessDet a 0 c = a * c := by
  unfold hessDet
  rw [Int.mul_zero, Int.sub_zero]

theorem hessDet_nonneg_of_iso {a b c : Int} (hd : b * b <= a * c) : 0 <= hessDet a b c :=
  Int.sub_nonneg_of_le hd

theorem hessDet_symm (a b c : Int) : hessDet c b a = hessDet a b c := by
  unfold hessDet
  rw [Int.mul_comm c a]

theorem hessDet_even_b (a b c : Int) : hessDet a (-b) c = hessDet a b c := by
  unfold hessDet
  rw [Int.neg_mul_neg]

theorem zpeSum2_nonneg {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) : 0 <= zpeSum2 w1 w2 :=
  Int.add_nonneg h1 h2

theorem zpeSum2_isotope_drop {wH1 wH2 wD1 wD2 : Int} (h1 : wD1 <= wH1) (h2 : wD2 <= wH2) :
    zpeSum2 wD1 wD2 <= zpeSum2 wH1 wH2 :=
  Int.add_le_add h1 h2

theorem zpeSum2_comm (w1 w2 : Int) : zpeSum2 w2 w1 = zpeSum2 w1 w2 :=
  Int.add_comm w2 w1

theorem zpeSum2_scale (k w1 w2 : Int) : zpeSum2 (k * w1) (k * w2) = k * zpeSum2 w1 w2 := by
  unfold zpeSum2
  rw [<- Int.mul_add k w1 w2]

end WatsonCrickHarmonicHessian
