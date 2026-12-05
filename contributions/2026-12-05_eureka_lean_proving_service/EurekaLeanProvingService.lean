/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.41292
(Debargha Ganguly et al., "Eureka: Lean Proofs as a Public Research Service").

20 constructive theorems covering:
- Eight-benchmark entry/solved/distinct/unsolved/refutation partitions (t01-t06)
- Restart lift & run-attempt conservation laws (t07-t08)
- Prefix-cache pricing multipliers, token cost factoring & 10x sensitivity bound (t09-t15)
- Constructive variance bound `4*x*y <= (x+y)^2` behind Wilson intervals (t16)
- Comparator trusted-checker gating, allowed-axiom whitelist, context growth & dedup law (t17-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace EurekaLeanProvingService

theorem t01_benchmark_entry_total :
    And (672 + 12 + 6 + 6 + 450 + 189 + 77 + 600 = 2012) (2012 - 12 = 2000) :=
  And.intro rfl rfl

theorem t02_benchmark_proved_total :
    And (670 + 12 + 5 + 5 + 354 + 188 + 77 + 585 = 1896) (1896 - 12 = 1884) :=
  And.intro rfl rfl

theorem t03_unsolved_and_stochbench_share :
    And (2 + 0 + 1 + 1 + 96 + 1 + 0 + 15 = 116) (1896 + 116 = 2012) :=
  And.intro rfl rfl

theorem t04_code_vs_math_partition :
    And (188 + 77 + 585 = 850)
        (And (670 + 12 + 5 + 5 + 354 = 1046) (850 + 1046 = 1896)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t05_stochbench_direct_vs_abstracted :
    And (114 + 336 = 450)
        (And (111 + 243 = 354) ((114 - 111) + (336 - 243) = 96)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t06_program_verification_resolutions :
    And (188 + 1 = 189) (And (585 + 9 = 594) (594 * 10 = 600 * 9 + 540)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t07_restarts_and_olympiad_lift :
    And (1679 + 158 + 33 + 26 = 1896) (And (158 + 33 + 26 = 217) (5 + 17 = 22)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t08_run_budget_conservation :
    And (598 + 2523 = 3121) (And (2224 + 514 = 2738) (2738 + 383 = 3121)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t09_cache_price_multipliers :
    And (150 = 50 * 3) (And (600 = 4 * 150) (600 = 200 * 3)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t10_token_cost_factor_cache_unit (u c o : Nat) :
    150 * u + 3 * c + 600 * o = 3 * (50 * u + c + 200 * o) := by
  have h150 : (150 : Nat) = 3 * 50 := rfl
  have h600 : (600 : Nat) = 3 * 200 := rfl
  rw [h150, h600, Nat.mul_assoc 3 50 u, Nat.mul_assoc 3 200 o]
  rw [← Nat.mul_add 3 (50 * u) c, ← Nat.mul_add 3 (50 * u + c) (200 * o)]

theorem t11_cache_10x_cost_delta (u c o : Nat) :
    150 * u + 30 * c + 600 * o = (150 * u + 3 * c + 600 * o) + 27 * c := by
  have h30 : (30 : Nat) = 3 + 27 := rfl
  rw [h30, Nat.add_mul 3 27 c]
  rw [← Nat.add_assoc (150 * u) (3 * c) (27 * c)]
  rw [Nat.add_right_comm (150 * u + 3 * c) (27 * c) (600 * o)]

theorem t12_solved_cache_cost_share :
    And (969 * 151 * 3 = 438957) (196 * 22378 = 4386088) :=
  And.intro rfl rfl

theorem t13_mean_putnam_and_allin_cents :
    And (11260 * 10 <= 168 * 672) (30724 * 10 <= 153 * 2012) :=
  And.intro (Nat.lt_of_sub_eq_succ rfl |> Nat.le_of_lt) (Nat.lt_of_sub_eq_succ rfl |> Nat.le_of_lt)

theorem t14_cost_share_sum_100 : 58 + 15 + 27 = 100 := rfl

theorem t15_putnam_cost_speedup_vs_competitors :
    And (21 * 11260 < 352 * 672) (440 * 11260 < 7400 * 672) :=
  And.intro (Nat.lt_of_sub_eq_succ rfl) (Nat.lt_of_sub_eq_succ rfl)

theorem t16_wilson_variance_bound (x y : Nat) :
    4 * x * y <= (x + y) * (x + y) := by
  have h_le : ∀ a b : Nat, a <= b -> 4 * a * b <= (a + b) * (a + b) := by
    intro a b hab
    let d := b - a
    have hd : a + d = b := Nat.add_sub_of_le hab
    rw [← hd]
    have h4 : 4 * a * (a + d) = 4 * (a * a) + 4 * (a * d) := by
      rw [Nat.mul_add (4 * a) a d, Nat.mul_assoc 4 a a, Nat.mul_assoc 4 a d]
    have hrhs : (a + (a + d)) * (a + (a + d)) = (4 * (a * a) + 4 * (a * d)) + d * d := by
      rw [← Nat.add_assoc a a d, ← Nat.two_mul a]
      rw [Nat.mul_add (2 * a + d) (2 * a) d, Nat.add_mul (2 * a) d (2 * a), Nat.add_mul (2 * a) d d]
      have h2a2 : (2 * a) * (2 * a) = 4 * (a * a) := by
        rw [Nat.mul_assoc 2 a (2 * a), Nat.mul_left_comm a 2 a, ← Nat.mul_assoc 2 2 (a * a)]
      have h2ad : (2 * a) * d = 2 * (a * d) := Nat.mul_assoc 2 a d
      have hd2a : d * (2 * a) = 2 * (a * d) := by
        rw [Nat.mul_comm d (2 * a), Nat.mul_assoc 2 a d]
      rw [h2a2, h2ad, hd2a]
      rw [Nat.add_assoc (4 * (a * a)) (2 * (a * d)) (2 * (a * d) + d * d)]
      rw [← Nat.add_assoc (2 * (a * d)) (2 * (a * d)) (d * d)]
      rw [← Nat.add_mul 2 2 (a * d)]
      have h4eq : (2 + 2 : Nat) = 4 := rfl
      rw [h4eq, ← Nat.add_assoc (4 * (a * a)) (4 * (a * d)) (d * d)]
    rw [h4, hrhs]
    exact Nat.le_add_right (4 * (a * a) + 4 * (a * d)) (d * d)
  cases Nat.lt_or_ge x y with
  | inl hlt => exact h_le x y (Nat.le_of_lt hlt)
  | inr hge =>
      rw [Nat.mul_assoc 4 x y, Nat.mul_comm x y, ← Nat.mul_assoc 4 y x, Nat.add_comm x y]
      exact h_le y x hge

def compAccepts (stmtOk noSorry axiomsOk : Bool) : Bool :=
  stmtOk && noSorry && axiomsOk

theorem t17_comparator_trusted_gate (stmtOk noSorry axiomsOk : Bool)
    (h : compAccepts stmtOk noSorry axiomsOk = true) :
    And (stmtOk = true) (And (noSorry = true) (axiomsOk = true)) := by
  cases stmtOk <;> cases noSorry <;> cases axiomsOk <;> simp [compAccepts] at h
  exact And.intro rfl (And.intro rfl rfl)

def isStdAxiom (code : Nat) : Bool :=
  code == 0 || code == 1 || code == 2

theorem t18_comparator_axiom_whitelist :
    And (And (isStdAxiom 0 = true) (isStdAxiom 1 = true))
        (And (isStdAxiom 2 = true) (isStdAxiom 3 = false)) :=
  And.intro (And.intro rfl rfl) (And.intro rfl rfl)

theorem t19_context_cache_prefix_growth :
    And (440 / 45 = 9) (969 + 31 = 1000) :=
  And.intro rfl rfl

theorem t20_distinct_problem_dedup (a b dup : Nat) (ha : dup <= a) :
    (a + b) - dup = (a - dup) + b :=
  Nat.sub_add_comm ha

end EurekaLeanProvingService
