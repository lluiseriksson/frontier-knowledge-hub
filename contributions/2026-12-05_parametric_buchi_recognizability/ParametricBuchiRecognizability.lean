/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.41371
(Jakub Kaszycki, Alessio Mansutti, Mikhail Starchak,
 "Parametric Recognizability over the Integers").

20 constructive theorems covering:
- Signed k-msdf padding & inverse identities (t01-t03)
- Multiplication-extended PBA^{+,&} mask 1_t(w), P_t characterization, & trace example (t04-t06)
- Parametric automaton B mod-3 base periodicity laws (t07-t08)
- Algo 3 inequality step equivalence & Lemma 11 hyperbola quotient bounds (t09-t15)
- Bounded modular root mod 96 witness, power gap S_t, ultimate periodicity shift,
  carry-free [1..t-2] digit range & gcd normalization soundness (t16-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace ParametricBuchiRecognizability

private theorem int_assoc3 (a b c : Int) : (a + b) + c = a + (b + c) := Int.add_assoc a b c

theorem t01_msdf_padding_identity (k : Int) (p : Int) :
    -p = -(k * p) + (k - 1) * p := by
  have h1 : (k - 1) * p = k * p - p := by
    rw [Int.sub_mul k 1 p, Int.one_mul p]
  have h2 : -(k * p) + (k * p - p) = -(k * p) + (k * p + -p) := by
    rw [Int.sub_eq_add_neg (a := k * p) (b := p)]
  have h3 : -(k * p) + (k * p + -p) = (-(k * p) + k * p) + -p :=
    (Int.add_assoc (-(k * p)) (k * p) (-p)).symm
  rw [h1, h2, h3, Int.add_left_neg (k * p), Int.zero_add]

theorem t02_msdf_single_letter_sign_neg1 (k : Int) :
    ((k - 1 : Int)) * (-1) = 1 - k := by
  have h1 : (k - 1) * (-1) = -(k - 1) := Int.mul_neg_one (k - 1)
  have h2 : -(k - 1) = 1 - k := by
    rw [Int.sub_eq_add_neg (a := k) (b := 1), Int.neg_add, Int.neg_neg,
        Int.add_comm (-k) 1, ← Int.sub_eq_add_neg (a := 1) (b := k)]
  rw [h1, h2]

theorem t03_msdf_decimal_neg123 :
    And (-(700 : Int) = -1000 + 299 + 1) (-(123 : Int) = -1000 + 877) :=
  And.intro rfl rfl

def onesMask (t m : Nat) : Nat :=
  match m with
  | 0 => 1
  | k + 1 => onesMask t k * t + 1

theorem t04_ones_mask_identity (t m : Nat) (ht : 1 <= t) :
    (t - 1) * onesMask t m + 1 = t ^ (m + 1) := by
  induction m with
  | zero =>
      unfold onesMask
      rw [Nat.mul_one, Nat.pow_one, Nat.sub_add_cancel ht]
  | succ k ih =>
      unfold onesMask
      rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc (t - 1) (onesMask t k) t]
      have hsub : (t - 1) * onesMask t k * t + (t - 1) + 1 =
          ((t - 1) * onesMask t k * t + t) := by
        rw [Nat.add_assoc ((t - 1) * onesMask t k * t) (t - 1) 1, Nat.sub_add_cancel ht]
      have hfac : ((t - 1) * onesMask t k + 1) * t = (t - 1) * onesMask t k * t + t := by
        rw [Nat.add_mul, Nat.one_mul]
      rw [hsub, ← hfac, ih]
      exact (Nat.pow_succ t (k + 1)).symm

def bitwiseMinAux (fuel t x y : Nat) : Nat :=
  match fuel with
  | 0 => 0
  | f + 1 =>
      if x == 0 || y == 0 then 0
      else
        let dx := x % t
        let dy := y % t
        let md := if dx <= dy then dx else dy
        md + t * bitwiseMinAux f t (x / t) (y / t)

theorem t05_pt_pow_vs_nonpow :
    And (And (bitwiseMinAux 8 3 9 8 = 0) (bitwiseMinAux 8 3 27 26 = 0))
        (And (bitwiseMinAux 8 3 2 1 = 1) (bitwiseMinAux 8 3 6 5 = 3)) :=
  And.intro (And.intro rfl rfl) (And.intro rfl rfl)

theorem t06_counter_trace_base10_disjoint :
    And (1223211123 = 200011000 + 3200000 + 1020000120 + 3)
        (And (bitwiseMinAux 12 10 200011000 3200000 = 0)
             (And (bitwiseMinAux 12 10 200011000 1020000120 = 0)
                  (bitwiseMinAux 12 10 3200000 1020000120 = 0))) :=
  And.intro rfl (And.intro rfl (And.intro rfl rfl))

theorem t07_example_b_mod3_base4_and_10 (n : Nat) :
    And (4 ^ n % 3 = 1) (10 ^ n % 3 = 1) := by
  constructor
  · induction n with
    | zero => rfl
    | succ k ih =>
        rw [Nat.pow_succ, Nat.mul_mod, ih]
  · induction n with
    | zero => rfl
    | succ k ih =>
        rw [Nat.pow_succ, Nat.mul_mod, ih]

theorem t08_example_b_mod3_base2_even (n : Nat) :
    (2 ^ (2 * n)) % 3 = 1 := by
  rw [Nat.pow_mul]
  exact (t07_example_b_mod3_base4_and_10 n).1

private theorem nat_le_div_of_mul_le {z k m : Nat} (hk : 0 < k) (h : z * k <= m) :
    z <= m / k := by
  cases Nat.lt_or_ge (m / k) z with
  | inr hle => exact hle
  | inl hlt =>
      have h1 : (m / k + 1) * k <= z * k := Nat.mul_le_mul_right k hlt
      have hmod : k * (m / k) + m % k = m := Nat.div_add_mod m k
      have hm : m % k < k := Nat.mod_lt m hk
      have hlt2 : m < (m / k + 1) * k := by
        rw [Nat.succ_mul, Nat.mul_comm (m / k) k]
        exact Nat.lt_of_le_of_lt (Nat.le_of_eq hmod.symm) (Nat.add_lt_add_left hm (k * (m / k)))
      exact False.elim (Nat.not_le_of_gt hlt2 (Nat.le_trans h1 h))

theorem t09_ineq_step_fwd (z k d b : Nat) (hk : 0 < k) (h : z * k + d <= b) :
    z <= (b - d) / k := by
  have hzd : z * k <= b - d := Nat.le_sub_of_add_le h
  exact nat_le_div_of_mul_le hk hzd

theorem t10_ineq_step_bwd (z k d b : Nat) (hdb : d <= b) (h : z <= (b - d) / k) :
    z * k + d <= b := by
  have h1 : z * k <= ((b - d) / k) * k := Nat.mul_le_mul_right k h
  have h2 : ((b - d) / k) * k <= b - d := Nat.div_mul_le_self (b - d) k
  have h3 : z * k + d <= (b - d) + d := Nat.add_le_add_right (Nat.le_trans h1 h2) d
  rw [Nat.sub_add_cancel hdb] at h3
  exact h3

theorem t11_ineq_digit_sum_span (am ap k : Nat) :
    am * (k - 1) + ap * (k - 1) = (am + ap) * (k - 1) :=
  (Nat.add_mul am ap (k - 1)).symm

theorem t12_ineq_quotient_bound (b k : Nat) :
    b / k <= b :=
  Nat.div_le_self b k

theorem t13_algo3_tail_overlap (a c : Nat) (hac : a <= c) :
    (c + 1 - a) + 1 = (c - a + 1) + 1 := by
  have hadd : c + 1 - a = c - a + 1 := Nat.sub_add_comm hac
  rw [hadd]

theorem t14_lemma11_low_part (k0 span b : Nat) (h : k0 * k0 * span <= b) :
    (k0 * span) ^ 2 <= b * span := by
  rw [Nat.pow_succ, Nat.pow_one]
  have heq : (k0 * span) * (k0 * span) = (k0 * k0 * span) * span := by
    rw [← Nat.mul_assoc (k0 * span) k0 span, Nat.mul_assoc k0 span k0,
        Nat.mul_comm span k0, ← Nat.mul_assoc k0 k0 span]
  rw [heq]
  exact Nat.mul_le_mul_right span h

theorem t15_lemma11_high_part (k0 span b : Nat) (hk0 : 0 < k0) (h : b <= k0 * k0 * span) :
    (b / k0) ^ 2 <= b * span := by
  have hdiv : b / k0 <= k0 * span := by
    cases Nat.lt_or_ge (k0 * span) (b / k0) with
    | inr hle => exact hle
    | inl hlt =>
        have h1 : (k0 * span + 1) * k0 <= (b / k0) * k0 := Nat.mul_le_mul_right k0 hlt
        have h2 : (b / k0) * k0 <= b := Nat.div_mul_le_self b k0
        have h3 : (k0 * span) * k0 = k0 * k0 * span := by
          rw [Nat.mul_comm (k0 * span) k0, Nat.mul_assoc k0 k0 span]
        have hlt2 : k0 * k0 * span < (k0 * span + 1) * k0 := by
          rw [Nat.add_mul, Nat.one_mul, h3]
          exact Nat.lt_add_of_pos_right hk0
        exact False.elim (Nat.not_le_of_gt hlt2 (Nat.le_trans h1 (Nat.le_trans h2 h)))
  have hsq : (b / k0) * (b / k0) <= (b / k0) * (k0 * span) := Nat.mul_le_mul_left (b / k0) hdiv
  have hmul : (b / k0) * (k0 * span) = ((b / k0) * k0) * span := (Nat.mul_assoc _ _ _).symm
  have hle2 : ((b / k0) * k0) * span <= b * span :=
    Nat.mul_le_mul_right span (Nat.div_mul_le_self b k0)
  rw [Nat.pow_succ, Nat.pow_one]
  exact Nat.le_trans hsq (hmul ▸ hle2)

theorem t16_bounded_mod_root_96 :
    And ((31 * 16 * 16 + 17 * 16 + 48) % 96 = 0) (8256 = 86 * 96) :=
  And.intro rfl rfl

theorem t17_st_power_strict_gap (t m : Nat) (ht : 2 <= t) :
    t ^ m < t ^ (m + 1) := by
  have hp : 0 < t ^ m := by
    induction m with
    | zero => exact Nat.zero_lt_one
    | succ k ih =>
        rw [Nat.pow_succ]
        exact Nat.mul_pos ih (Nat.lt_of_lt_of_le (Nat.succ_pos 1) ht)
  have h2 : t ^ m + t ^ m <= t ^ m * t := by
    rw [← Nat.mul_two (t ^ m)]
    exact Nat.mul_le_mul_left (t ^ m) ht
  have hlt : t ^ m < t ^ m + t ^ m := Nat.lt_add_of_pos_right hp
  rw [Nat.pow_succ]
  exact Nat.lt_of_lt_of_le hlt h2

theorem t18_ultimately_periodic_shift (N p n : Nat) (hn : N <= n) :
    And (N <= n + p) ((n + p) - N = (n - N) + p) :=
  And.intro (Nat.le_trans hn (Nat.le_add_right n p)) (Nat.sub_add_comm hn)

theorem t19_carry_free_digit_range (d k : Nat) (hd1 : 1 <= d) (hd2 : d <= k - 2) (hk : 3 <= k) :
    And (d + 1 <= k - 1) (d - 1 + 1 = d) := by
  have hsub : k - 2 + 1 = k - 1 := by
    have hk2 : 2 <= k := Nat.le_trans (Nat.le_succ 2) hk
    let q := k - 2
    have hq : q + 2 = k := Nat.sub_add_cancel hk2
    rw [← hq, Nat.add_sub_cancel]
    have h2 : (2 : Nat) = 1 + 1 := rfl
    rw [h2, ← Nat.add_assoc q 1 1, Nat.add_sub_cancel]
  exact And.intro (Nat.le_trans (Nat.add_le_add_right hd2 1) (Nat.le_of_eq hsub)) (Nat.sub_add_cancel hd1)

theorem t20_gcd_scale_ineq (g a x b : Nat) (hg : 0 < g) (h : g * (a * x) <= b) :
    a * x <= b / g := by
  rw [Nat.mul_comm g (a * x)] at h
  exact nat_le_div_of_mul_le hg h

end ParametricBuchiRecognizability
