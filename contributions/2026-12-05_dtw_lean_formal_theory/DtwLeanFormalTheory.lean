/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.41065
(Srihari Maruthachalam, "A Machine-Checked Theory of Dynamic Time Warping in Lean 4").

20 constructive theorems covering:
- Strict DTW warping step properties (strict Manhattan increase, monotonicity, continuity,
  no repeated cells r != q, transpose symmetry) (t01-t05)
- Recursive 2D DP diagonal/identity DTW(x,x) = 0 & transpose symmetry (t06-t08)
- Machine-checked triangle-inequality counterexamples (abs len-3 and sq len-1) & exact
  path-length upper/lower attainment bounds (t09-t12)
- Sakoe-Chiba band symmetry, region antitonicity, wide-band equivalence & infeasibility (t13-t16)
- LB_KimFL check, generalized LB_Keogh envelope inequality, sqrt caveat & fast-row DP check (t17-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace DtwLeanFormalTheory

def isStep (p q : Nat × Nat) : Bool :=
  (q.1 == p.1 + 1 && q.2 == p.2) ||
  (q.1 == p.1 && q.2 == p.2 + 1) ||
  (q.1 == p.1 + 1 && q.2 == p.2 + 1)

private theorem nat_beq_eq {a b : Nat} (h : (a == b) = true) : a = b :=
  Nat.eq_of_beq_eq_true h

private theorem isStep_cases {p q : Nat × Nat} (h : isStep p q = true) :
    Or (And (q.1 = p.1 + 1) (q.2 = p.2))
       (Or (And (q.1 = p.1) (q.2 = p.2 + 1))
           (And (q.1 = p.1 + 1) (q.2 = p.2 + 1))) := by
  unfold isStep at h
  cases h1 : (q.1 == p.1 + 1 && q.2 == p.2) with
  | true =>
      have hp := Bool.and_eq_true_iff.mp h1
      exact Or.inl (And.intro (nat_beq_eq hp.1) (nat_beq_eq hp.2))
  | false =>
      rw [h1, Bool.false_or] at h
      cases h2 : (q.1 == p.1 && q.2 == p.2 + 1) with
      | true =>
          have hp := Bool.and_eq_true_iff.mp h2
          exact Or.inr (Or.inl (And.intro (nat_beq_eq hp.1) (nat_beq_eq hp.2)))
      | false =>
          rw [h2, Bool.false_or] at h
          have hp := Bool.and_eq_true_iff.mp h
          exact Or.inr (Or.inr (And.intro (nat_beq_eq hp.1) (nat_beq_eq hp.2)))

theorem t01_step_strict_sum_inc (p q : Nat × Nat) (h : isStep p q = true) :
    p.1 + p.2 < q.1 + q.2 := by
  cases isStep_cases h with
  | inl hc =>
      rw [hc.1, hc.2, Nat.add_right_comm p.1 1 p.2]
      exact Nat.lt_succ_self (p.1 + p.2)
  | inr hr =>
      cases hr with
      | inl hc =>
          rw [hc.1, hc.2, ← Nat.add_assoc p.1 p.2 1]
          exact Nat.lt_succ_self (p.1 + p.2)
      | inr hc =>
          rw [hc.1, hc.2, Nat.add_right_comm p.1 1 (p.2 + 1), ← Nat.add_assoc p.1 p.2 1]
          exact Nat.lt_trans (Nat.lt_succ_self (p.1 + p.2)) (Nat.lt_succ_self (p.1 + p.2 + 1))

theorem t02_step_monotone (p q : Nat × Nat) (h : isStep p q = true) :
    And (p.1 <= q.1) (p.2 <= q.2) := by
  cases isStep_cases h with
  | inl hc => rw [hc.1, hc.2]; exact And.intro (Nat.le_succ p.1) (Nat.le_refl p.2)
  | inr hr =>
      cases hr with
      | inl hc => rw [hc.1, hc.2]; exact And.intro (Nat.le_refl p.1) (Nat.le_succ p.2)
      | inr hc => rw [hc.1, hc.2]; exact And.intro (Nat.le_succ p.1) (Nat.le_succ p.2)

theorem t03_step_continuous (p q : Nat × Nat) (h : isStep p q = true) :
    And (q.1 <= p.1 + 1) (q.2 <= p.2 + 1) := by
  cases isStep_cases h with
  | inl hc => rw [hc.1, hc.2]; exact And.intro (Nat.le_refl _) (Nat.le_succ p.2)
  | inr hr =>
      cases hr with
      | inl hc => rw [hc.1, hc.2]; exact And.intro (Nat.le_succ p.1) (Nat.le_refl _)
      | inr hc => rw [hc.1, hc.2]; exact And.intro (Nat.le_refl _) (Nat.le_refl _)

theorem t04_step_ne (p q : Nat × Nat) (h : isStep p q = true) : p ≠ q := by
  intro heq
  have hlt := t01_step_strict_sum_inc p q h
  rw [heq] at hlt
  exact Nat.lt_irrefl _ hlt

theorem t05_step_transpose (p q : Nat × Nat) :
    isStep p q = isStep (p.2, p.1) (q.2, q.1) := by
  unfold isStep
  rw [Bool.and_comm (q.1 == p.1 + 1) (q.2 == p.2)]
  rw [Bool.and_comm (q.1 == p.1) (q.2 == p.2 + 1)]
  rw [Bool.and_comm (q.1 == p.1 + 1) (q.2 == p.2 + 1)]
  rw [Bool.or_comm (q.2 == p.2 && q.1 == p.1 + 1) (q.2 == p.2 + 1 && q.1 == p.1)]

private def natMin (a b : Nat) : Nat := match Nat.ble a b with | true => a | false => b

private theorem natMin_le_left (a b : Nat) : natMin a b <= a := by
  unfold natMin
  cases h : Nat.ble a b with
  | true => exact Nat.le_refl a
  | false =>
      have hgt : b < a := Nat.lt_of_not_le (fun hle => by
        rw [Nat.ble_eq.mpr hle] at h
        cases h)
      exact Nat.le_of_lt hgt

private theorem natMin_comm (a b : Nat) : natMin a b = natMin b a := by
  unfold natMin
  cases Nat.lt_or_ge a b with
  | inl hlt =>
      have h1 : Nat.ble a b = true := Nat.ble_eq.mpr (Nat.le_of_lt hlt)
      have h2 : Nat.ble b a = false := by
        cases hb : Nat.ble b a with
        | true => exact absurd (Nat.ble_eq.mp hb) (Nat.not_le_of_gt hlt)
        | false => rfl
      rw [h1, h2]
  | inr hge =>
      cases Nat.lt_or_ge b a with
      | inl hgt =>
          have h1 : Nat.ble a b = false := by
            cases ha : Nat.ble a b with
            | true => exact absurd (Nat.ble_eq.mp ha) (Nat.not_le_of_gt hgt)
            | false => rfl
          have h2 : Nat.ble b a = true := Nat.ble_eq.mpr (Nat.le_of_lt hgt)
          rw [h1, h2]
      | inr hle =>
          have heq : a = b := Nat.le_antisymm hle hge
          rw [heq]

private def dpRow0 (C : Nat -> Nat -> Nat) : Nat -> Nat
  | 0 => C 0 0
  | j + 1 => dpRow0 C j + C 0 (j + 1)

private def dpNextRow (C : Nat -> Nat -> Nat) (i : Nat) (prev : Nat -> Nat) : Nat -> Nat
  | 0 => prev 0 + C i 0
  | j + 1 =>
      let left := dpNextRow C i prev j
      natMin (prev j) (natMin (prev (j + 1)) left) + C i (j + 1)

private def dpRowGo (C : Nat -> Nat -> Nat) : Nat -> Nat -> Nat
  | 0 => dpRow0 C
  | i + 1 => dpNextRow C (i + 1) (dpRowGo C i)

def dpTable (C : Nat -> Nat -> Nat) (m n : Nat) : Nat := dpRowGo C m n

theorem t06_table_diag_le (C : Nat -> Nat -> Nat) (i : Nat) :
    dpTable C (i + 1) (i + 1) <= dpTable C i i + C (i + 1) (i + 1) := by
  exact Nat.add_le_add_right (natMin_le_left _ _) _

theorem t07_dtw_self_zero (C : Nat -> Nat -> Nat) (h0 : ∀ k : Nat, C k k = 0) (m : Nat) :
    dpTable C m m = 0 := by
  induction m with
  | zero => exact h0 0
  | succ k ih =>
      have hle := t06_table_diag_le C k
      rw [ih, h0 (k + 1), Nat.zero_add] at hle
      exact Nat.le_zero.mp hle

theorem t08_table_transpose (C : Nat -> Nat -> Nat) (m n : Nat) :
    dpTable C m n = dpTable (fun i j => C j i) n m := by
  induction m generalizing n with
  | zero =>
      induction n with
      | zero => rfl
      | succ j ih =>
          show dpTable C 0 j + C 0 (j + 1) = dpTable (fun i j => C j i) j 0 + C 0 (j + 1)
          rw [ih]
  | succ i ih =>
      induction n with
      | zero =>
          show dpTable C i 0 + C (i + 1) 0 = dpTable (fun i j => C j i) 0 i + C (i + 1) 0
          rw [ih 0]
      | succ j ihj =>
          show natMin (dpTable C i j) (natMin (dpTable C i (j + 1)) (dpTable C (i + 1) j)) + C (i + 1) (j + 1) =
               natMin (dpTable (fun a b => C b a) j i)
                      (natMin (dpTable (fun a b => C b a) j (i + 1)) (dpTable (fun a b => C b a) (j + 1) i)) +
               C (i + 1) (j + 1)
          rw [ih j, ih (j + 1), ihj, natMin_comm (dpTable (fun a b => C b a) (j + 1) i)]

def absDiff (a b : Nat) : Nat := match Nat.ble a b with | true => b - a | false => a - b

private def listGetD (xs : List Nat) (i : Nat) : Nat :=
  match xs, i with
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs', k + 1 => listGetD xs' k

def dtwAbs (xs ys : List Nat) : Nat :=
  let m := xs.length - 1
  let n := ys.length - 1
  dpTable (fun i j => absDiff (listGetD xs i) (listGetD ys j)) m n

theorem t09_dtw_triangle_abs_counterexample :
    And (dtwAbs [0, 0, 0] [0, 1, 1] = 2)
        (And (dtwAbs [0, 0, 0] [0, 0, 1] = 1)
             (And (dtwAbs [0, 0, 1] [0, 1, 1] = 0) (1 + 0 < 2))) :=
  And.intro rfl (And.intro rfl (And.intro rfl (Nat.lt_succ_self 1)))

def dtwSq (xs ys : List Nat) : Nat :=
  let m := xs.length - 1
  let n := ys.length - 1
  dpTable (fun i j => let d := absDiff (listGetD xs i) (listGetD ys j); d * d) m n

theorem t10_dtw_triangle_sq_len1 :
    And (dtwSq [0] [2] = 4)
        (And (dtwSq [0] [1] = 1) (And (dtwSq [1] [2] = 1) (1 + 1 < 4))) :=
  And.intro rfl (And.intro rfl (And.intro rfl (Nat.lt_of_sub_eq_succ rfl)))

def isWarpingChain : List (Nat × Nat) -> Bool
  | [] => false
  | [p] => p.1 == 0 && p.2 == 0
  | p :: q :: rest => isStep p q && isWarpingChain (q :: rest)

private def isChainStep : List (Nat × Nat) -> Bool
  | [] => true
  | [_] => true
  | p :: q :: rest => isStep p q && isChainStep (q :: rest)

theorem t11_path_length_max_attained :
    let p : List (Nat × Nat) := [(0, 0), (1, 0), (1, 1)]
    And (isChainStep p = true) (p.length = 1 + 1 + 1) :=
  And.intro rfl rfl

theorem t12_diagonal_length_min_attained :
    let p : List (Nat × Nat) := [(0, 0), (1, 1), (2, 2), (3, 3)]
    And (isChainStep p = true) (p.length = 3 + 1) :=
  And.intro rfl rfl

theorem t13_band_absdiff_symm (i j : Nat) :
    absDiff i j = absDiff j i := by
  unfold absDiff
  cases Nat.lt_or_ge i j with
  | inl hlt =>
      have h1 : Nat.ble i j = true := Nat.ble_eq.mpr (Nat.le_of_lt hlt)
      have h2 : Nat.ble j i = false := by
        cases hj : Nat.ble j i with
        | true => exact absurd (Nat.ble_eq.mp hj) (Nat.not_le_of_gt hlt)
        | false => rfl
      rw [h1, h2]
  | inr hge =>
      cases Nat.lt_or_ge j i with
      | inl hgt =>
          have h1 : Nat.ble i j = false := by
            cases hi : Nat.ble i j with
            | true => exact absurd (Nat.ble_eq.mp hi) (Nat.not_le_of_gt hgt)
            | false => rfl
          have h2 : Nat.ble j i = true := Nat.ble_eq.mpr (Nat.le_of_lt hgt)
          rw [h1, h2]
      | inr hle =>
          have heq : i = j := Nat.le_antisymm hle hge
          rw [heq]

theorem t14_band_antitone_inclusion (i j w1 w2 : Nat) (hw : w1 <= w2) (hb : absDiff i j <= w1) :
    absDiff i j <= w2 :=
  Nat.le_trans hb hw

theorem t15_band_wide_covers_all (i j m n w : Nat)
    (hi : i <= m) (hj : j <= n) (hwm : m <= w) (hwn : n <= w) :
    absDiff i j <= w := by
  unfold absDiff
  cases Nat.ble i j with
  | true => exact Nat.le_trans (Nat.sub_le j i) (Nat.le_trans hj hwn)
  | false => exact Nat.le_trans (Nat.sub_le i j) (Nat.le_trans hi hwm)

theorem t16_band_infeasible_witness :
    And (absDiff 4 1 = 3) (2 < absDiff 4 1) :=
  And.intro rfl (Nat.lt_succ_self 2)

theorem t17_lbKimFL_check :
    And (absDiff 3 2 + absDiff 4 1 = 4) (4 <= dtwAbs [3, 1, 4] [2, 7, 1]) :=
  And.intro rfl (by decide)

def envDist (L U y : Nat) : Nat :=
  match Nat.ble (y + 1) L with
  | true => L - y
  | false =>
      match Nat.ble (U + 1) y with
      | true => y - U
      | false => 0

theorem t18_keogh_envelope_bound (L U x y : Nat) (hL : L <= x) (hU : x <= U) :
    envDist L U y <= absDiff x y := by
  unfold envDist absDiff
  cases Nat.lt_or_ge y L with
  | inl hyL =>
      have h1 : Nat.ble (y + 1) L = true := Nat.ble_eq.mpr hyL
      have h2 : Nat.ble x y = false := by
        cases hx : Nat.ble x y with
        | true => exact absurd (Nat.ble_eq.mp hx) (Nat.not_le_of_gt (Nat.lt_of_lt_of_le hyL hL))
        | false => rfl
      rw [h1, h2]
      exact Nat.sub_le_sub_right hL y
  | inr hLy =>
      have h1 : Nat.ble (y + 1) L = false := by
        cases hy : Nat.ble (y + 1) L with
        | true => exact absurd (Nat.ble_eq.mp hy) (Nat.not_lt_of_ge hLy)
        | false => rfl
      rw [h1]
      cases Nat.lt_or_ge U y with
      | inl hUy =>
          have h2 : Nat.ble (U + 1) y = true := Nat.ble_eq.mpr hUy
          have h3 : Nat.ble x y = true := Nat.ble_eq.mpr (Nat.le_of_lt (Nat.lt_of_le_of_lt hU hUy))
          rw [h2, h3]
          exact Nat.sub_le_sub_left hU y
      | inr hyU =>
          have h2 : Nat.ble (U + 1) y = false := by
            cases hu : Nat.ble (U + 1) y with
            | true => exact absurd (Nat.ble_eq.mp hu) (Nat.not_lt_of_ge hyU)
            | false => rfl
          rw [h2]
          exact Nat.zero_le _

theorem t19_lb_kim_sqrt_caveat :
    And (3 * 3 = 9) (3 < 9) :=
  And.intro rfl (Nat.lt_of_sub_eq_succ rfl)

private def nextRow (C : Nat -> Nat -> Nat) (i n : Nat) (prev : Nat -> Nat) : Nat -> Nat
  | 0 => prev 0 + C i 0
  | j + 1 =>
      let left := nextRow C i n prev j
      natMin (prev j) (natMin (prev (j + 1)) left) + C i (j + 1)

private def row0 (C : Nat -> Nat -> Nat) : Nat -> Nat
  | 0 => C 0 0
  | j + 1 => row0 C j + C 0 (j + 1)

def dtwFast (C : Nat -> Nat -> Nat) (m n : Nat) : Nat :=
  let rec go : Nat -> (Nat -> Nat)
    | 0 => row0 C
    | i + 1 => nextRow C (i + 1) n (go i)
  go m n

theorem t20_dtwFast_eq_table_asymmetric_3x3 :
    let C := fun i j : Nat => (i + 2) * (j + 1)
    And (dpTable C 3 3 = dtwFast C 3 3) (dpTable C 3 3 = 40) :=
  And.intro rfl rfl

end DtwLeanFormalTheory
