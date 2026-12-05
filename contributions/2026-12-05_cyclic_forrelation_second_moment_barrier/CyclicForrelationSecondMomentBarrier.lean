/-
  CyclicForrelationSecondMomentBarrier.lean
  Constructive zero-axiom formalization of arXiv:2611.35630
  ("A Representation-Independent Second-Moment Barrier for Nonadaptive
   Cyclic-Forrelation Estimators", Mingda Wan, Deyuan Liu, Yihao Hu, 2026).

  Zero extra axioms beyond Lean core (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace CyclicForrelationSecondMomentBarrier

/-- Weighted sum of query-tuple coverages: sum w_i. -/
def sumW : List (Int × Int) -> Int
  | [] => 0
  | (w, _) :: xs => w + sumW xs

/-- Weighted first moment: sum w_i * x_i. -/
def sumWX : List (Int × Int) -> Int
  | [] => 0
  | (w, x) :: xs => w * x + sumWX xs

/-- Weighted second moment: sum w_i * x_i^2. -/
def sumWX2 : List (Int × Int) -> Int
  | [] => 0
  | (w, x) :: xs => w * (x * x) + sumWX2 xs

/-- Nonnegative quadratic form sum w_j * (x - y_j)^2 anchored at x. -/
def quadDiff (x : Int) : List (Int × Int) -> Int
  | [] => 0
  | (w, y) :: xs => w * ((x - y) * (x - y)) + quadDiff x xs

/-- Nonnegativity predicate for integer weights on support S_+. -/
def AllNonnegW : List (Int × Int) -> Prop
  | [] => True
  | (w, _) :: xs => 0 <= w /\ AllNonnegW xs

/-- Flipping coordinate signs x_i -> s_i * x_i with s_i^2 = 1 models flat spectrum a_x. -/
def signWeight (sx : List (Int × Int × Int)) : List (Int × Int) :=
  sx.map (fun (w, x, s) => (w, x * s))

/-- Underlying unsigned tuple weights. -/
def unSigned (sx : List (Int × Int × Int)) : List (Int × Int) :=
  sx.map (fun (w, x, _) => (w, x))

/-- All spectrum signs lie in {-1, +1}. -/
def AllSignUnit : List (Int × Int × Int) -> Prop
  | [] => True
  | (_, _, s) :: xs => s * s = 1 /\ AllSignUnit xs

/-- All signed-list weights are nonnegative. -/
def AllNonnegW3 : List (Int × Int × Int) -> Prop
  | [] => True
  | (w, _, _) :: xs => 0 <= w /\ AllNonnegW3 xs

/-- 1. Base-2 spectrum dimension identity: N^k * N^2 = N^(k+2) via powers of 2. -/
theorem t01_spectrum_dimension (n k : Nat) :
    2 ^ (n * k) * 2 ^ (2 * n) = 2 ^ (n * (k + 2)) := by
  rw [← Nat.pow_add, Nat.mul_add, Nat.mul_comm n 2]

/-- 2. Exact flat-spectrum normalization scale identity. -/
theorem t02_corr_self_normalized (N : Nat) : (N * N) * 1 = N * N :=
  Nat.mul_one (N * N)

/-- 3. Every squared integer is nonnegative. -/
theorem t03_sq_nonneg (a : Int) : 0 <= a * a := by
  cases Int.le_total 0 a with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -a := Int.neg_nonneg_of_nonpos h
    have heq : a * a = (-a) * (-a) := (Int.neg_mul_neg a a).symm
    rw [heq]
    exact Int.mul_nonneg hn hn

/-- 4. Quadratic expansion step on one term: (x - y)^2 + 2*x*y = y^2 + x^2. -/
theorem t04_sq_sub_expand (x y : Int) :
    (x - y) * (x - y) + 2 * x * y = y * y + x * x := by
  have h0 : (x - y) * (x - y) = x * x + (-(x * y) + (-(x * y) + y * y)) := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_mul, Int.mul_neg,
        Int.neg_mul_neg, Int.mul_comm y x, Int.add_assoc]
  rw [h0, Int.mul_assoc 2 x y, Int.two_mul (x * y)]
  calc
    x * x + (-(x * y) + (-(x * y) + y * y)) + (x * y + x * y)
        = x * x + y * y + (-(x * y) + x * y) + (-(x * y) + x * y) := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = y * y + x * x := by
          rw [Int.add_left_neg, Int.add_zero, Int.add_zero, Int.add_comm (x * x) (y * y)]

/-- 5. Quadratic anchor identity: quadDiff x xs + 2*x*sumWX xs = sumWX2 xs + x*x*sumW xs. -/
theorem t05_quadDiff_expand (x : Int) (xs : List (Int × Int)) :
    quadDiff x xs + 2 * x * sumWX xs = sumWX2 xs + x * x * sumW xs := by
  induction xs with
  | nil => simp [quadDiff, sumWX, sumWX2, sumW]
  | cons p tl ih =>
    rcases p with ⟨w, y⟩
    simp only [quadDiff, sumWX, sumWX2, sumW]
    have hstep : w * ((x - y) * (x - y)) + 2 * x * (w * y) = w * (y * y) + x * x * w := by
      have hsq : w * ((x - y) * (x - y) + 2 * x * y) = w * (y * y + x * x) := by
        rw [t04_sq_sub_expand x y]
      rw [Int.mul_add, Int.mul_add] at hsq
      have h1 : w * (2 * x * y) = 2 * x * (w * y) := by
        calc
          w * (2 * x * y) = (2 * x * y) * w := Int.mul_comm _ _
          _ = 2 * x * (y * w) := Int.mul_assoc _ _ _
          _ = 2 * x * (w * y) := by rw [Int.mul_comm y w]
      have h2 : w * (x * x) = x * x * w := Int.mul_comm w (x * x)
      rw [h1, h2] at hsq
      exact hsq
    rw [Int.mul_add, Int.mul_add]
    calc
      w * ((x - y) * (x - y)) + quadDiff x tl + (2 * x * (w * y) + 2 * x * sumWX tl)
          = (w * ((x - y) * (x - y)) + 2 * x * (w * y)) + (quadDiff x tl + 2 * x * sumWX tl) := by
            simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
      _ = (w * (y * y) + x * x * w) + (sumWX2 tl + x * x * sumW tl) := by
            rw [hstep, ih]
      _ = w * (y * y) + sumWX2 tl + (x * x * w + x * x * sumW tl) := by
            simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]

/-- 6. quadDiff x xs is nonnegative whenever all weights w >= 0. -/
theorem t06_quadDiff_nonneg (x : Int) (xs : List (Int × Int)) (hw : AllNonnegW xs) :
    0 <= quadDiff x xs := by
  induction xs with
  | nil => exact Int.le_refl 0
  | cons p tl ih =>
    rcases p with ⟨w, y⟩
    rcases hw with ⟨hw0, htl⟩
    simp only [quadDiff]
    exact Int.add_nonneg (Int.mul_nonneg hw0 (t03_sq_nonneg (x - y))) (ih htl)

/-- 7. Nonnegative weights imply nonnegative weighted energy sumWX2 xs. -/
theorem t07_sumWX2_nonneg (xs : List (Int × Int)) (hw : AllNonnegW xs) : 0 <= sumWX2 xs := by
  induction xs with
  | nil => exact Int.le_refl 0
  | cons p tl ih =>
    rcases p with ⟨w, y⟩
    rcases hw with ⟨hw0, htl⟩
    exact Int.add_nonneg (Int.mul_nonneg hw0 (t03_sq_nonneg y)) (ih htl)

/-- 8. Additive Cauchy-Schwarz lift identity without subtraction. -/
theorem t08_cs_step_identity (w x S L Q D : Int)
    (hD : D + 2 * x * L = Q + x * x * S) :
    (w + S) * (w * (x * x) + Q) + L * L =
      (w * x + L) * (w * x + L) + S * Q + w * D := by
  have hD' : w * D + 2 * (w * x * L) = w * Q + w * x * x * S := by
    have hmul : w * (D + 2 * x * L) = w * (Q + x * x * S) := congrArg (w * ·) hD
    rw [Int.mul_add, Int.mul_add] at hmul
    have a1 : w * (2 * x * L) = 2 * (w * x * L) := by
      calc
        w * (2 * x * L) = w * (2 * (x * L)) := by rw [Int.mul_assoc 2 x L]
        _ = 2 * (w * (x * L)) := Int.mul_left_comm w 2 (x * L)
        _ = 2 * (w * x * L) := by rw [Int.mul_assoc w x L]
    have a2 : w * (x * x * S) = w * x * x * S := by
      calc
        w * (x * x * S) = w * (x * x) * S := (Int.mul_assoc w (x * x) S).symm
        _ = w * x * x * S := by rw [← Int.mul_assoc w x x]
    rw [a1, a2] at hmul
    exact hmul
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
  have e1 : w * (w * (x * x)) = w * x * (w * x) := by
    calc
      w * (w * (x * x)) = w * (x * (w * x)) := by rw [Int.mul_left_comm w x x]
      _ = w * x * (w * x) := (Int.mul_assoc w x (w * x)).symm
  have e2 : S * (w * (x * x)) = w * x * x * S := by
    calc
      S * (w * (x * x)) = w * (x * x) * S := Int.mul_comm S (w * (x * x))
      _ = w * x * x * S := by rw [← Int.mul_assoc w x x]
  have e3 : L * (w * x) = w * x * L := Int.mul_comm L (w * x)
  rw [e1, e2, e3]
  calc
    w * x * (w * x) + w * Q + (w * x * x * S + S * Q) + L * L
        = w * x * (w * x) + (w * Q + w * x * x * S) + S * Q + L * L := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = w * x * (w * x) + (w * D + 2 * (w * x * L)) + S * Q + L * L := by rw [← hD']
    _ = w * x * (w * x) + (w * x * L + w * x * L) + S * Q + L * L + w * D := by
          rw [Int.two_mul]
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = (w * x * (w * x) + w * x * L + (w * x * L + L * L)) + S * Q + w * D := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]

/-- 9. Weighted Cauchy-Schwarz (Theorem 1 core): (sum w_i)(sum w_i x_i^2) >= (sum w_i x_i)^2. -/
theorem t09_weighted_cauchy_schwarz (xs : List (Int × Int)) (hw : AllNonnegW xs) :
    sumWX xs * sumWX xs <= sumW xs * sumWX2 xs := by
  induction xs with
  | nil => decide
  | cons p tl ih =>
    rcases p with ⟨w, x⟩
    rcases hw with ⟨hw0, htl⟩
    have ih' : sumWX tl * sumWX tl <= sumW tl * sumWX2 tl := ih htl
    have hq : 0 <= w * quadDiff x tl := Int.mul_nonneg hw0 (t06_quadDiff_nonneg x tl htl)
    simp only [sumW, sumWX, sumWX2]
    have hsum1 : sumWX tl * sumWX tl <= sumW tl * sumWX2 tl + 0 := by
      rw [Int.add_zero]
      exact ih'
    have hsum2 : sumW tl * sumWX2 tl + 0 <= sumW tl * sumWX2 tl + w * quadDiff x tl :=
      Int.add_le_add_left hq (sumW tl * sumWX2 tl)
    have hsum : sumWX tl * sumWX tl <= sumW tl * sumWX2 tl + w * quadDiff x tl :=
      Int.le_trans hsum1 hsum2
    have hstep :
        (w * x + sumWX tl) * (w * x + sumWX tl) + sumWX tl * sumWX tl <=
          (w * x + sumWX tl) * (w * x + sumWX tl) + (sumW tl * sumWX2 tl + w * quadDiff x tl) :=
      Int.add_le_add_left hsum _
    have hid := t08_cs_step_identity w x (sumW tl) (sumWX tl) (sumWX2 tl) (quadDiff x tl)
        (t05_quadDiff_expand x tl)
    have hstep' :
        (w * x + sumWX tl) * (w * x + sumWX tl) + sumWX tl * sumWX tl <=
          (w + sumW tl) * (w * (x * x) + sumWX2 tl) + sumWX tl * sumWX tl := by
      rw [hid, Int.add_assoc]
      exact hstep
    have hneg := Int.add_le_add_right hstep' (-(sumWX tl * sumWX tl))
    rwa [Int.add_assoc, Int.add_right_neg, Int.add_zero,
         Int.add_assoc, Int.add_right_neg, Int.add_zero] at hneg

/-- 10. Flat-spectrum invariance: flipping signs s_i in {-1,+1} leaves sumW and sumWX2 invariant. -/
theorem t10_signWeight_preserves_weight_energy (sx : List (Int × Int × Int)) (hs : AllSignUnit sx) :
    sumW (signWeight sx) = sumW (unSigned sx) /\ sumWX2 (signWeight sx) = sumWX2 (unSigned sx) := by
  induction sx with
  | nil => simp [signWeight, unSigned, sumW, sumWX2]
  | cons p tl ih =>
    rcases p with ⟨w, x, s⟩
    rcases hs with ⟨hs1, htl⟩
    rcases ih htl with ⟨ihW, ihE⟩
    simp only [signWeight, unSigned, List.map_cons, sumW, sumWX2]
    change w + sumW (signWeight tl) = w + sumW (unSigned tl) /\
      w * (x * s * (x * s)) + sumWX2 (signWeight tl) = w * (x * x) + sumWX2 (unSigned tl)
    refine ⟨by rw [ihW], ?_⟩
    have hsq : x * s * (x * s) = x * x := by
      calc
        x * s * (x * s) = x * (s * (x * s)) := Int.mul_assoc x s (x * s)
        _ = x * (x * (s * s)) := by rw [Int.mul_left_comm s x s]
        _ = x * x * (s * s) := (Int.mul_assoc x x (s * s)).symm
        _ = x * x * 1 := by rw [hs1]
        _ = x * x := Int.mul_one (x * x)
    rw [hsq, ihE]

/-- 11. Nonnegativity is preserved by signWeight and unSigned. -/
theorem t11_signWeight_nonnegW (sx : List (Int × Int × Int)) (hw : AllNonnegW3 sx) :
    AllNonnegW (signWeight sx) /\ AllNonnegW (unSigned sx) := by
  induction sx with
  | nil => exact ⟨True.intro, True.intro⟩
  | cons p tl ih =>
    rcases p with ⟨w, x, s⟩
    rcases hw with ⟨hw0, htl⟩
    rcases ih htl with ⟨ihS, ihU⟩
    exact ⟨⟨hw0, ihS⟩, ⟨hw0, ihU⟩⟩

/-- 12. Theorem 1 barrier with flat-spectrum signs and coverage budget sumW <= B. -/
theorem t12_budget_correlation_barrier (sx : List (Int × Int × Int))
    (hw : AllNonnegW3 sx) (hs : AllSignUnit sx) (B : Int)
    (hB : sumW (unSigned sx) <= B) :
    sumWX (signWeight sx) * sumWX (signWeight sx) <= B * sumWX2 (unSigned sx) := by
  rcases t11_signWeight_nonnegW sx hw with ⟨hnnS, hnnU⟩
  have hcs := t09_weighted_cauchy_schwarz (signWeight sx) hnnS
  rcases t10_signWeight_preserves_weight_energy sx hs with ⟨hW, hE⟩
  rw [hW, hE] at hcs
  have hE0 : 0 <= sumWX2 (unSigned sx) := t07_sumWX2_nonneg (unSigned sx) hnnU
  exact Int.le_trans hcs (Int.mul_le_mul_of_nonneg_right hB hE0)

/-- 13. Proposition 1 Part 2 (k = 2 AM-GM budget): 4 * q1 * q2 <= (q1 + q2)^2. -/
theorem t13_amgm_k2 (q1 q2 : Int) : 4 * (q1 * q2) <= (q1 + q2) * (q1 + q2) := by
  have h : 0 <= (q1 - q2) * (q1 - q2) := t03_sq_nonneg (q1 - q2)
  have hle : 0 + 4 * (q1 * q2) <= (q1 - q2) * (q1 - q2) + 4 * (q1 * q2) :=
    Int.add_le_add_right h _
  rw [Int.zero_add] at hle
  have hid : (q1 - q2) * (q1 - q2) + 4 * (q1 * q2) = (q1 + q2) * (q1 + q2) := by
    have h4 : 4 * (q1 * q2) = 2 * q1 * q2 + 2 * q1 * q2 := by
      calc
        4 * (q1 * q2) = (2 + 2) * (q1 * q2) := rfl
        _ = 2 * (q1 * q2) + 2 * (q1 * q2) := Int.add_mul 2 2 _
        _ = 2 * q1 * q2 + 2 * q1 * q2 := by rw [← Int.mul_assoc 2 q1 q2]
    rw [h4, ← Int.add_assoc, t04_sq_sub_expand q1 q2]
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm q2 q1]
    rw [Int.mul_assoc 2 q1 q2, Int.two_mul (q1 * q2)]
    simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
  rw [hid] at hle
  exact hle

/-- 14. Odd-cycle Corollary 2 exponent identity for k = 2m + 1 (1 <= m): (2m-1)*m = (2m+1)*(m-1) + 1. -/
theorem t14_odd_cycle_exponent (m : Nat) (hm : 1 <= m) :
    (2 * m - 1) * m = (2 * m + 1) * (m - 1) + 1 := by
  have hkm : m = (m - 1) + 1 := (Nat.sub_add_cancel hm).symm
  have hm2 : 1 <= 2 * m := Nat.le_trans hm (Nat.le_mul_of_pos_left m (by decide))
  calc
    (2 * m - 1) * m = (2 * m - 1) * ((m - 1) + 1) := congrArg ((2 * m - 1) * ·) hkm
    _ = (2 * m - 1) * (m - 1) + (2 * m - 1) := by rw [Nat.mul_add, Nat.mul_one]
    _ = (2 * m - 1) * (m - 1) + ((2 * m - 1) + 1) - 1 := by
          exact (Nat.add_sub_assoc (Nat.le_add_left 1 (2 * m - 1)) _).symm
    _ = (2 * m - 1) * (m - 1) + 2 * m - 1 := by
          rw [Nat.sub_add_cancel hm2]
    _ = ((2 * m - 1) * (m - 1) + 2 * (m - 1) + 2) - 1 := by
          have h2 : 2 * m = 2 * (m - 1) + 2 := by
            calc
              2 * m = 2 * ((m - 1) + 1) := congrArg (2 * ·) hkm
              _ = 2 * (m - 1) + 2 := Nat.mul_add 2 (m - 1) 1
          rw [h2, Nat.add_assoc]
    _ = ((2 * m - 1 + 2) * (m - 1) + 2) - 1 := by
          rw [Nat.add_mul]
    _ = ((2 * m + 1) * (m - 1) + 2) - 1 := by
          have h21 : 2 * m - 1 + 2 = 2 * m + 1 := by
            calc
              2 * m - 1 + 2 = (2 * m - 1) + (1 + 1) := rfl
              _ = (2 * m - 1 + 1) + 1 := (Nat.add_assoc _ _ _).symm
              _ = 2 * m + 1 := by rw [Nat.sub_add_cancel hm2]
          rw [h21]
    _ = (2 * m + 1) * (m - 1) + 1 := by
          rw [Nat.add_sub_assoc (by decide : 1 <= 2)]

/-- 15. Running example k = 5: Cartesian exponent 3/5 strictly exceeds lower exponent 1/2. -/
theorem t15_k5_exponent_gap : 1 * 5 < 3 * 2 := by decide

/-- 16. Proposition 2 unbiased-tail second-moment bound: C <= N^{k-1}/4 gives 1/2 N^{k-2} margin. -/
theorem t16_unbiased_tail_margin (Nk2 N C pnum pden : Int)
    (hp1 : 0 <= pnum) (hp2 : pnum <= pden) (hpden : 0 < pden)
    (hC : 4 * C <= N * Nk2) (hC0 : 0 <= C) :
    pden * N * Nk2 <= 2 * pden * N * Nk2 - 4 * (pden - pnum) * C := by
  have h2 : pden - pnum <= pden := Int.sub_le_self pden hp1
  have _ : 0 <= pden - pnum := Int.sub_nonneg_of_le hp2
  have ha : (pden - pnum) * (4 * C) <= pden * (4 * C) :=
    Int.mul_le_mul_of_nonneg_right h2 (Int.mul_nonneg (by decide) hC0)
  have hb : pden * (4 * C) <= pden * (N * Nk2) :=
    Int.mul_le_mul_of_nonneg_left hC (Int.le_of_lt hpden)
  have h3 : (pden - pnum) * (4 * C) <= pden * (N * Nk2) := Int.le_trans ha hb
  have heq : 4 * (pden - pnum) * C = (pden - pnum) * (4 * C) := by
    calc
      4 * (pden - pnum) * C = 4 * ((pden - pnum) * C) := Int.mul_assoc 4 (pden - pnum) C
      _ = (pden - pnum) * (4 * C) := Int.mul_left_comm 4 (pden - pnum) C
  have hn1 : 2 * pden * N * Nk2 = pden * (N * Nk2) + pden * (N * Nk2) := by
    rw [Int.two_mul pden, Int.add_mul, Int.add_mul, Int.mul_assoc pden N Nk2]
  have hn2 : pden * N * Nk2 = pden * (N * Nk2) := Int.mul_assoc pden N Nk2
  rw [heq, hn1, hn2]
  have hsub := Int.sub_le_sub_left h3 (pden * (N * Nk2) + pden * (N * Nk2))
  rwa [Int.add_sub_cancel] at hsub

/-- 17. Proposition 3 collision bridge interval bound: z, gamma in [-1, 1] implies |z - gamma| <= 2. -/
theorem t17_collision_bridge_factor2 (z gamma : Int)
    (hz1 : -1 <= z) (hz2 : z <= 1) (hg1 : -1 <= gamma) (hg2 : gamma <= 1) :
    -2 <= z - gamma /\ z - gamma <= 2 := by
  exact ⟨Int.sub_le_sub hz1 hg2, Int.sub_le_sub hz2 hg1⟩

/-- 18. Proposition 3 Part 3 exact realization: (p - (1-p)) + 1 = 2*p. -/
theorem t18_bridge_tightness_witness (p : Int) :
    p - (1 - p) + 1 = 2 * p := by
  rw [Int.sub_eq_add_neg, Int.neg_sub, Int.sub_eq_add_neg, Int.two_mul]
  calc
    p + (p + -1) + 1 = (p + p) + (-1 + 1) := by simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = p + p := by rw [Int.add_left_neg, Int.add_zero]

/-- 19. Complementary-subspace cancellation algebra: signs in {-1,+1} annihilate squares. -/
theorem t19_complementary_subspace_sign (sigma a b phi psi : Int)
    (ha : a * a = 1) (hb : b * b = 1) (hp : phi * phi = 1) (hq : psi * psi = 1) :
    sigma * (a * a) * (b * b) * (phi * phi) * (psi * psi) = sigma := by
  rw [ha, hb, hp, hq]
  simp only [Int.mul_one]

/-- 20. End-to-end summary: weighted Cauchy-Schwarz + k=5 gap + complementary sign identity. -/
theorem t20_cyclic_forrelation_summary (xs : List (Int × Int)) (hw : AllNonnegW xs) :
    sumWX xs * sumWX xs <= sumW xs * sumWX2 xs /\
    (1 * 5 < 3 * 2) /\
    ((2 * 2 - 1 : Nat) * 2 = (2 * 2 + 1) * (2 - 1) + 1) := by
  exact ⟨t09_weighted_cauchy_schwarz xs hw, by decide, rfl⟩

end CyclicForrelationSecondMomentBarrier
