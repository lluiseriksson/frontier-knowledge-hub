/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10985
  Wielens et al. — Ring Josephson Junction Array Effective Harmonic Periodicity & Kirchhoff Bound
  (20 theorems, Init-only).
-/

namespace RingJosephsonNeffMean

def neffNum (n1 n2 : Int) : Int := 2 * (n1 * n1) * (n2 * n2)

def neffDen (n1 n2 : Int) : Int := n1 * n1 + n2 * n2

def squidCur (ic s1 s2 : Int) : Int := ic * s1 + ic * s2

theorem rj_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem neffNum_nonneg (n1 n2 : Int) : 0 <= neffNum n1 n2 := by
  unfold neffNum
  exact Int.mul_nonneg (Int.mul_nonneg (by decide) (rj_sq_nonneg n1)) (rj_sq_nonneg n2)

theorem neffDen_nonneg (n1 n2 : Int) : 0 <= neffDen n1 n2 :=
  Int.add_nonneg (rj_sq_nonneg n1) (rj_sq_nonneg n2)

theorem neffNum_comm (n1 n2 : Int) : neffNum n2 n1 = neffNum n1 n2 := by
  unfold neffNum
  rw [Int.mul_assoc 2 (n2 * n2) (n1 * n1), Int.mul_comm (n2 * n2) (n1 * n1)]
  rw [<- Int.mul_assoc 2 (n1 * n1) (n2 * n2)]

theorem neffDen_comm (n1 n2 : Int) : neffDen n2 n1 = neffDen n1 n2 := by
  unfold neffDen
  exact Int.add_comm (n2 * n2) (n1 * n1)

theorem neff_diag_id (n : Int) : neffNum n n = (n * n) * neffDen n n := by
  unfold neffNum neffDen
  rw [<- Int.two_mul (n * n), Int.mul_comm (n * n) (2 * (n * n))]

theorem neff_lower_left {n1 n2 : Int} (h : n1 * n1 <= n2 * n2) :
    (n1 * n1) * neffDen n1 n2 <= neffNum n1 n2 := by
  unfold neffDen neffNum
  rw [Int.mul_add (n1 * n1) (n1 * n1) (n2 * n2)]
  have h1 := Int.mul_le_mul_of_nonneg_left h (rj_sq_nonneg n1)
  have h2 := Int.add_le_add_right h1 ((n1 * n1) * (n2 * n2))
  rw [<- Int.two_mul ((n1 * n1) * (n2 * n2)), <- Int.mul_assoc 2 (n1 * n1) (n2 * n2)] at h2
  exact h2

theorem neff_upper_right {n1 n2 : Int} (h : n1 * n1 <= n2 * n2) :
    neffNum n1 n2 <= (n2 * n2) * neffDen n1 n2 := by
  unfold neffDen neffNum
  rw [Int.mul_add (n2 * n2) (n1 * n1) (n2 * n2), Int.mul_comm (n2 * n2) (n1 * n1)]
  have h1 := Int.mul_le_mul_of_nonneg_right h (rj_sq_nonneg n2)
  have h2 := Int.add_le_add_left h1 ((n1 * n1) * (n2 * n2))
  rw [<- Int.two_mul ((n1 * n1) * (n2 * n2)), <- Int.mul_assoc 2 (n1 * n1) (n2 * n2)] at h2
  exact h2

theorem neff_between_squares {n1 n2 : Int} (h : n1 * n1 <= n2 * n2) :
    (n1 * n1) * neffDen n1 n2 <= neffNum n1 n2 /\ neffNum n1 n2 <= (n2 * n2) * neffDen n1 n2 :=
  And.intro (neff_lower_left h) (neff_upper_right h)

theorem neff_le_am_num (n1 n2 : Int) : 4 * (n1 * n1) * (n2 * n2) <= neffDen n1 n2 * neffDen n1 n2 := by
  apply Int.le_of_sub_nonneg
  unfold neffDen
  have hsq : 0 <= (n1 * n1 - n2 * n2) * (n1 * n1 - n2 * n2) := rj_sq_nonneg _
  have hex : (n1 * n1 + n2 * n2) * (n1 * n1 + n2 * n2) - 4 * (n1 * n1) * (n2 * n2) =
      (n1 * n1 - n2 * n2) * (n1 * n1 - n2 * n2) := by
    have hgen : forall a b : Int, (a + b) * (a + b) - 4 * a * b = (a - b) * (a - b) := by
      intro a b
      rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
      rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
      rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
      rw [<- Int.two_mul (a * b), Int.mul_assoc 4 a b]
      rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
      rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
      rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
      rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
      rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
      rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b)]
      rw [@Int.sub_eq_add_neg (a * a + b * b + 2 * (a * b)) (4 * (a * b))]
      rw [Int.add_assoc (a * a + b * b) (2 * (a * b)) (-(4 * (a * b)))]
      have h24 : 2 * (a * b) + -(4 * (a * b)) = -(2 * (a * b)) := by
        have h4 : 4 * (a * b) = 2 * (a * b) + 2 * (a * b) := by
          have h2 : (4 : Int) = 2 + 2 := rfl
          rw [h2, Int.add_mul 2 2 (a * b)]
        rw [h4, @Int.neg_add (2 * (a * b)) (2 * (a * b)), <- Int.add_assoc (2 * (a * b)) (-(2 * (a * b))) (-(2 * (a * b)))]
        rw [Int.add_right_neg, Int.zero_add]
      rw [h24, <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]
    exact hgen (n1 * n1) (n2 * n2)
  rw [hex]
  exact hsq

theorem neff_harm_le_geom (n1 n2 : Int) : 2 * neffNum n1 n2 <= neffDen n1 n2 * neffDen n1 n2 := by
  have h := neff_le_am_num n1 n2
  unfold neffNum
  have h4 : 2 * (2 * (n1 * n1) * (n2 * n2)) = 4 * (n1 * n1) * (n2 * n2) := by
    rw [<- Int.mul_assoc 2 (2 * (n1 * n1)) (n2 * n2), <- Int.mul_assoc 2 2 (n1 * n1)]
    rfl
  rw [h4]
  exact h

theorem neffDen_scale (c n1 n2 : Int) : neffDen (c * n1) (c * n2) = c * c * neffDen n1 n2 := by
  unfold neffDen
  have hf : forall x : Int, (c * x) * (c * x) = c * c * (x * x) := by
    intro x
    rw [Int.mul_assoc c x (c * x), Int.mul_comm x (c * x), Int.mul_assoc c x x, <- Int.mul_assoc c c (x * x)]
  rw [hf n1, hf n2, <- Int.mul_add (c * c) (n1 * n1) (n2 * n2)]

theorem neffNum_zero_left (n2 : Int) : neffNum 0 n2 = 0 := by
  unfold neffNum
  rw [Int.mul_zero 0, Int.mul_zero 2, Int.zero_mul]

theorem neffDen_pos_left {n1 n2 : Int} (h : 0 < n1) : 0 < neffDen n1 n2 := by
  unfold neffDen
  exact Int.add_pos_of_pos_of_nonneg (Int.mul_pos h h) (rj_sq_nonneg n2)

theorem squidCur_factored (ic s1 s2 : Int) : squidCur ic s1 s2 = ic * (s1 + s2) :=
  (Int.mul_add ic s1 s2).symm

theorem squidCur_le_two_ic {ic s1 s2 : Int} (hic : 0 <= ic) (h1 : s1 <= 1) (h2 : s2 <= 1) :
    squidCur ic s1 s2 <= 2 * ic := by
  rw [squidCur_factored]
  have hs : s1 + s2 <= 2 := Int.add_le_add h1 h2
  have hm := Int.mul_le_mul_of_nonneg_left hs hic
  rw [Int.mul_comm ic 2] at hm
  exact hm

theorem squidCur_ge_neg_two_ic {ic s1 s2 : Int} (hic : 0 <= ic) (h1 : -1 <= s1) (h2 : -1 <= s2) :
    -(2 * ic) <= squidCur ic s1 s2 := by
  rw [squidCur_factored]
  have hs : -2 <= s1 + s2 := Int.add_le_add h1 h2
  have hm := Int.mul_le_mul_of_nonneg_left hs hic
  have hn : ic * (-2) = -(2 * ic) := by
    rw [Int.mul_neg ic 2, Int.mul_comm ic 2]
  rw [hn] at hm
  exact hm

theorem squidCur_zero_anti (ic s : Int) : squidCur ic s (-s) = 0 := by
  rw [squidCur_factored, Int.add_right_neg, Int.mul_zero]

theorem squidCur_symm (ic s : Int) : squidCur ic s s = 2 * (ic * s) := by
  unfold squidCur
  exact (Int.two_mul (ic * s)).symm

theorem squidCur_swap (ic s1 s2 : Int) : squidCur ic s2 s1 = squidCur ic s1 s2 := by
  unfold squidCur
  exact Int.add_comm (ic * s2) (ic * s1)

end RingJosephsonNeffMean
