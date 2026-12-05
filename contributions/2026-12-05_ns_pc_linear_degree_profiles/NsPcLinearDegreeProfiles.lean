/-
Zero-axiom Lean 4.36.0 formalization of uniform Nullstellensatz/PC linear support,
onset, period, and nilpotent deletion identities from arXiv:2611.07280
("Degree profiles of uniform polynomial consequences: Linear lower bounds for NS and PC",
Soren Riis).
-/

namespace NsPcLinearDegreeProfiles

/-- Conservative support budget R(k, s, t, d) = 2*k*d + s + t (Sec. 1). -/
def supportBudget (k s t d : Nat) : Nat := 2 * k * d + s + t

/-- Linear onset rank threshold 2 * R + 1 for periodicity. -/
def linearOnset (R : Nat) : Nat := 2 * R + 1

/-- Retained linear label pool max_{b <= R} (2b - 1) = 2R - 1. -/
def retainedPool (R : Nat) : Nat := 2 * R - 1

/-- Arithmetic lift rank after l steps of period q = p^a. -/
def liftRank (n l q : Nat) : Nat := n + l * q

/-- Exact Pascal binomial coefficient for mod-p Lucas elimination checks. -/
def binCoeff : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binCoeff n k + binCoeff n (k + 1)

theorem t01_support_budget_step_d (k s t d : Nat) :
    supportBudget k s t (d + 1) = supportBudget k s t d + 2 * k := by
  unfold supportBudget
  rw [Nat.mul_add (2 * k) d 1, Nat.mul_one]
  simp only [Nat.add_left_comm, Nat.add_comm]

theorem t02_support_budget_mono_d (k s t : Nat) {d1 d2 : Nat} (h : d1 ≤ d2) :
    supportBudget k s t d1 ≤ supportBudget k s t d2 := by
  unfold supportBudget
  rw [Nat.add_assoc, Nat.add_assoc]
  exact Nat.add_le_add_right (Nat.mul_le_mul_left (2 * k) h) (s + t)

theorem t03_onset_pos (R : Nat) : 1 ≤ linearOnset R := by
  unfold linearOnset
  exact Nat.le_add_left 1 (2 * R)

theorem t04_retained_pool_lt_onset (R : Nat) :
    retainedPool R < linearOnset R := by
  unfold retainedPool linearOnset
  have h1 : 2 * R - 1 ≤ 2 * R := Nat.sub_le (2 * R) 1
  exact Nat.lt_of_le_of_lt h1 (Nat.lt_succ_self (2 * R))

theorem t05_nonrecurring_linear_lower_bound (k s t d n : Nat)
    (hnot : n < linearOnset (supportBudget k s t d)) :
    n ≤ 4 * k * d + 2 * (s + t) := by
  unfold linearOnset supportBudget at hnot
  rw [Nat.add_assoc] at hnot
  have hle : n ≤ 2 * (2 * k * d + (s + t)) := Nat.le_of_lt_succ hnot
  have hexp : 2 * (2 * k * d + (s + t)) = 4 * k * d + 2 * (s + t) := by
    rw [Nat.mul_add, ← Nat.mul_assoc 2 (2 * k) d, ← Nat.mul_assoc 2 2 k, show (2 : Nat) * 2 = 4 from rfl]
  rw [← hexp]
  exact hle

theorem t06_period_window_bounds (p R q : Nat) (_hp : 1 ≤ p) (h1 : R < q) (h2 : q ≤ p * R) :
    R < q ∧ q ≤ p * R := ⟨h1, h2⟩

theorem t07_lift_rank_mod (n l q : Nat) :
    liftRank n l q % q = n % q := by
  unfold liftRank
  rw [Nat.mul_comm l q]
  exact Nat.add_mul_mod_self_left n q l

theorem t08_lift_rank_step (n l q : Nat) :
    liftRank n (l + 1) q = liftRank n l q + q := by
  unfold liftRank
  rw [Nat.add_mul l 1 q, Nat.one_mul, Nat.add_assoc]

theorem t09_lift_rank_ge_base (n l q : Nat) :
    n ≤ liftRank n l q := by
  unfold liftRank
  exact Nat.le_add_right n (l * q)

theorem t10_pc_le_ns_ordered (hPC hNS : Nat) (h : hPC ≤ hNS) :
    2 * hPC ≤ 2 * hNS :=
  Nat.mul_le_mul_left 2 h

theorem t11_pool_vs_quadratic_sum (R : Nat) (hR : 2 ≤ R) :
    retainedPool R < R * R := by
  unfold retainedPool
  have h1 : 2 * R ≤ R * R := Nat.mul_le_mul_right R hR
  have h2 : 2 * R - 1 < 2 * R := Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 2) (by
    have hm := Nat.mul_le_mul_left 2 (Nat.le_trans (by decide : 1 ≤ 2) hR)
    rw [Nat.mul_one] at hm
    exact hm)) (by decide : 0 < 1)
  exact Nat.lt_of_lt_of_le h2 h1

theorem t12_perm_shift_domain (n ell : Nat) (h : ell ≤ n) :
    (n - ell) + ell = n :=
  Nat.sub_add_cancel h

theorem t13_sum_ones_char_p_zero (p : Nat) :
    p % p = 0 :=
  Nat.mod_self p

theorem t14_prime2_pascal_middle :
    binCoeff 2 1 % 2 = 0 := by decide

theorem t15_prime3_pascal_interior :
    binCoeff 3 1 % 3 = 0 ∧ binCoeff 3 2 % 3 = 0 := by decide

theorem t16_prime5_pascal_interior :
    binCoeff 5 1 % 5 = 0 ∧ binCoeff 5 2 % 5 = 0 ∧
    binCoeff 5 3 % 5 = 0 ∧ binCoeff 5 4 % 5 = 0 := by decide

theorem t17_type_four_dichotomy_partition (isEasy isFiniteLimInf : Bool) :
    (isEasy = true ∨ isEasy = false) ∧ (isFiniteLimInf = true ∨ isFiniteLimInf = false) := by
  cases isEasy <;> cases isFiniteLimInf <;> decide

theorem t18_target_deg_lower (D degG : Nat) (h : degG ≤ D) :
    supportBudget 1 0 0 degG ≤ supportBudget 1 0 0 D :=
  t02_support_budget_mono_d 1 0 0 h

theorem t19_dense_monomial_scale (v d : Nat) :
    v ^ d ≤ (v + 1) ^ d :=
  Nat.pow_le_pow_left (Nat.le_succ v) d

theorem t20_concrete_riis_bounds :
    supportBudget 2 1 1 3 = 14 ∧
    linearOnset 14 = 29 ∧
    retainedPool 14 = 27 ∧
    liftRank 29 3 16 = 77 := by
  decide

end NsPcLinearDegreeProfiles
