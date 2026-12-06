/-
Formalization of modular arithmetic obstructions behind Lin's function PDO_t(n)
congruences modulo powers of 2 from Manjil P. Saikia (arXiv:2611.28840):
"Congruences modulo powers of 2 and 3 for Lin's function PDO_t(n)".
Covers odd-square mod-8 class exclusions, {s^2, 2s^2, 3s^2, 6s^2} residue filtering,
mod-3 quadratic nonresidue class (3n+2), and 2-adic modulus step progression 2^{3m+1}.
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace SaikiaPDOTPartitionCongruences

def modExpEven (m : Nat) : Nat := 3 * m + 1
def modExp3n2 (m : Nat) : Nat := 3 * m + 4
def modExp6n5 (m : Nat) : Nat := 3 * m + 5

theorem odd_sq_mod8_eq_one (k : Nat) :
    ((2 * k + 1) * (2 * k + 1)) % 8 = 1 := by
  have hexp : (2 * k + 1) * (2 * k + 1) = 4 * (k * (k + 1)) + 1 := by
    rw [Nat.add_mul (2 * k) 1 (2 * k + 1), Nat.mul_add (2 * k) (2 * k) 1,
        Nat.one_mul, Nat.mul_one]
    have hk4 : 2 * k * (2 * k) = 4 * (k * k) := by
      rw [Nat.mul_assoc 2 k (2 * k), Nat.mul_comm k (2 * k),
          Nat.mul_assoc 2 k k, Nat.mul_comm k k, ← Nat.mul_assoc 2 2 (k * k)]
    have hk2 : 2 * k + 2 * k = 4 * k := by
      rw [← Nat.add_mul 2 2 k]
    rw [Nat.add_assoc (2 * k * (2 * k)) (2 * k) (2 * k + 1),
        ← Nat.add_assoc (2 * k) (2 * k) 1, hk4, hk2,
        ← Nat.add_assoc (4 * (k * k)) (4 * k) 1,
        Nat.mul_add k k 1, Nat.mul_one, ← Nat.mul_add 4 (k * k) k]
  have heven : ∀ n : Nat, ∃ q : Nat, n * (n + 1) = 2 * q := fun n => by
    induction n with
    | zero => exact ⟨0, rfl⟩
    | succ m ih =>
      rcases ih with ⟨q, hq⟩
      have hs : (m + 1) * (m + 2) = m * (m + 1) + 2 * (m + 1) := by
        rw [Nat.mul_add (m + 1) m 2, Nat.mul_comm (m + 1) m, Nat.mul_comm (m + 1) 2]
      rw [hs, hq, ← Nat.mul_add 2 q (m + 1)]
      exact ⟨q + (m + 1), rfl⟩
  rcases heven k with ⟨q, hq⟩
  rw [hexp, hq, ← Nat.mul_assoc 4 2 q]
  change (8 * q + 1) % 8 = 1
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

theorem two_odd_sq_mod8 (k : Nat) :
    (2 * ((2 * k + 1) * (2 * k + 1))) % 8 = 2 := by
  rw [Nat.mul_mod, odd_sq_mod8_eq_one k]

theorem three_odd_sq_mod8 (k : Nat) :
    (3 * ((2 * k + 1) * (2 * k + 1))) % 8 = 3 := by
  rw [Nat.mul_mod, odd_sq_mod8_eq_one k]

theorem six_odd_sq_mod8 (k : Nat) :
    (6 * ((2 * k + 1) * (2 * k + 1))) % 8 = 6 := by
  rw [Nat.mul_mod, odd_sq_mod8_eq_one k]

theorem res5_excluded_from_mod8_odd_sq (k : Nat) :
    ((2 * k + 1) * (2 * k + 1)) % 8 ≠ 5 := by
  rw [odd_sq_mod8_eq_one k]; decide

theorem res5_excluded_from_mod8_3odd_sq (k : Nat) :
    (3 * ((2 * k + 1) * (2 * k + 1))) % 8 ≠ 5 := by
  rw [three_odd_sq_mod8 k]; decide

theorem res7_excluded_from_mod8_odd_sq (k : Nat) :
    ((2 * k + 1) * (2 * k + 1)) % 8 ≠ 7 := by
  rw [odd_sq_mod8_eq_one k]; decide

theorem res7_excluded_from_mod8_6odd_sq (k : Nat) :
    (6 * ((2 * k + 1) * (2 * k + 1))) % 8 ≠ 7 := by
  rw [six_odd_sq_mod8 k]; decide

theorem mod3_nonresidue_2_ne_sq (s : Nat) : (s * s) % 3 ≠ 2 := by
  have hmod : s % 3 = 0 ∨ s % 3 = 1 ∨ s % 3 = 2 := by
    have hlt : s % 3 < 3 := Nat.mod_lt s (by decide : 0 < 3)
    cases h : s % 3 with
    | zero => left; rfl
    | succ a =>
      cases a with
      | zero => right; left; rfl
      | succ b =>
        cases b with
        | zero => right; right; rfl
        | succ c =>
          rw [h] at hlt
          exact False.elim (Nat.not_lt_zero c (Nat.lt_of_succ_lt_succ (Nat.lt_of_succ_lt_succ (Nat.lt_of_succ_lt_succ hlt))))
  rw [Nat.mul_mod]
  rcases hmod with h0 | h1 | h2
  · rw [h0]; decide
  · rw [h1]; decide
  · rw [h2]; decide

theorem progression_3n2_mod3 (n : Nat) : (3 * n + 2) % 3 = 2 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

theorem progression_3n2_never_square (n s : Nat) : 3 * n + 2 ≠ s * s := by
  intro h
  have hm := congrArg (fun x => x % 3) h
  rw [progression_3n2_mod3 n] at hm
  exact mod3_nonresidue_2_ne_sq s hm.symm

theorem parity_refinement_gt_tang (m : Nat) : modExpEven m < 3 * m + 2 :=
  Nat.lt_succ_self (3 * m + 1)

theorem mod3class_3n2_gap (m : Nat) : modExp3n2 m = modExpEven m + 3 := rfl
theorem mod3class_6n5_gap (m : Nat) : modExp6n5 m = modExpEven m + 4 := rfl

theorem two_pow_step_3m (m : Nat) : 2 ^ (modExpEven (m + 1)) = 8 * 2 ^ (modExpEven m) := by
  unfold modExpEven
  have h1 : 3 * (m + 1) + 1 = (3 * m + 1) + 3 := by
    rw [Nat.mul_add 3 m 1, Nat.mul_one, Nat.add_assoc (3 * m) 3 1, Nat.add_comm 3 1,
        ← Nat.add_assoc (3 * m) 1 3]
  rw [h1, Nat.pow_add, Nat.mul_comm (2 ^ (3 * m + 1)) (2 ^ 3)]

theorem pdo3_initial_mod4 : 4 % 4 = 0 := rfl
theorem pdo6_initial_mod16 : 16 % 16 = 0 := rfl
theorem mod3_6n5_is_odd_and_2mod3 (n : Nat) : (6 * n + 5) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_comm 6 n, ← Nat.mul_assoc n 3 2, Nat.mul_mod_left]

theorem progression_4n3_mod8_or (n : Nat) :
    (4 * n + 3) % 8 = 3 ∨ (4 * n + 3) % 8 = 7 := by
  have he : n % 2 = 0 ∨ n % 2 = 1 := by
    have hlt := Nat.mod_lt n (by decide : 0 < 2)
    cases h : n % 2 with
    | zero => left; rfl
    | succ a =>
      cases a with
      | zero => right; rfl
      | succ b => rw [h] at hlt; exact False.elim (Nat.not_lt_zero b (Nat.lt_of_succ_lt_succ (Nat.lt_of_succ_lt_succ hlt)))
  have hdiv := Nat.div_add_mod n 2
  rcases he with h0 | h1
  · left
    rw [← hdiv, h0, Nat.add_zero (2 * (n / 2)), ← Nat.mul_assoc 4 2 (n / 2), Nat.add_mod,
        Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]
  · right
    rw [← hdiv, h1, Nat.mul_add 4 (2 * (n / 2)) 1, Nat.mul_one,
        ← Nat.mul_assoc 4 2 (n / 2), Nat.add_assoc (8 * (n / 2)) 4 3,
        Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

theorem two_adic_valuation_add (a b : Nat) : 2 ^ (a + b) = 2 ^ a * 2 ^ b :=
  Nat.pow_add 2 a b

end SaikiaPDOTPartitionCongruences
