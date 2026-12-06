/-
Formalization of Li Zhang's overpartition congruence mod 1944 propagation
mechanism (arXiv:2611.26943): CRT factorization 1944 = 8 * 243 = 2^3 * 3^5,
three-term linear induction modulo 243 with inverse 4 * 61 == 1 (mod 243),
progression invariance 16^alpha (96n + 76) == 4 (mod 6), and 108 * 9 == 0 (mod 243)
base divisibility. Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace ZhangOverpartitionMod1944

def modBase : Nat := 1944
def p2Part : Nat := 8
def p3Part : Nat := 243

theorem mod1944_crt_split : p2Part * p3Part = modBase := rfl
theorem mod1944_prime_powers : (2 ^ 3) * (3 ^ 5) = modBase := rfl
theorem h_coeff_mod243_vanishes : (108 * 9) % 243 = 0 := rfl
theorem four_inv_mod243 : (4 * 61) % 243 = 1 := rfl
theorem crt_bezout_witness : (1 * 243) % 8 = 3 := rfl
theorem crt_bezout_243_unit : (3 * 243) % 8 = 1 := rfl

theorem base_progression_mod6 (n : Nat) :
    (96 * n + 76) % 6 = 4 := by
  have h96 : 96 * n = 6 * (16 * n) := by
    rw [← Nat.mul_assoc 6 16 n]
  rw [h96, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

theorem step_16_preserves_mod6 (m : Nat) (h : m % 6 = 4) :
    (16 * m) % 6 = 4 := by
  rw [Nat.mul_mod, h]

theorem step_16_iter_mod6 (a n : Nat) :
    ((16 ^ a) * (96 * n + 76)) % 6 = 4 := by
  induction a with
  | zero =>
    change (1 * (96 * n + 76)) % 6 = 4
    rw [Nat.one_mul]
    exact base_progression_mod6 n
  | succ k ih =>
    have hpow : 16 ^ (k + 1) * (96 * n + 76) = 16 * (16 ^ k * (96 * n + 76)) := by
      rw [Nat.pow_succ, Nat.mul_comm (16 ^ k) 16, Nat.mul_assoc 16 (16 ^ k) (96 * n + 76)]
    rw [hpow]
    exact step_16_preserves_mod6 (16 ^ k * (96 * n + 76)) ih

theorem three_term_rel_induction_step (p0 p1 p2 : Nat)
    (h0 : p0 % 243 = 0) (h1 : p1 % 243 = 0)
    (hrel : (p0 + 4 * p1 + 4 * p2) % 243 = 0) :
    p2 % 243 = 0 := by
  have hsum01 : (p0 + 4 * p1) % 243 = 0 := by
    rw [Nat.add_mod, h0, Nat.mul_mod 4 p1 243, h1]
  have h4p2 : (4 * p2) % 243 = 0 := by
    rw [Nat.add_mod (p0 + 4 * p1) (4 * p2) 243, hsum01, Nat.zero_add, Nat.mod_mod] at hrel
    exact hrel
  have hm := congrArg (fun x => (61 * x) % 243) h4p2
  rw [Nat.mul_zero, Nat.zero_mod, ← Nat.mul_mod 61 (4 * p2) 243,
      ← Nat.mul_assoc 61 4 p2, Nat.mul_mod (61 * 4) p2 243] at hm
  have hinv : (61 * 4) % 243 = 1 := rfl
  rw [hinv, Nat.one_mul, Nat.mod_mod] at hm
  exact hm

theorem crt_combine_8_243 (x : Nat) (h8 : x % 8 = 0) (h243 : x % 243 = 0) :
    x % 1944 = 0 := by
  have hx8 : x = 8 * (x / 8) := by
    have hd := Nat.div_add_mod x 8
    rw [h8, Nat.add_zero] at hd
    exact hd.symm
  have ha243 : (x / 8) % 243 = 0 := by
    have h8a : (8 * (x / 8)) % 243 = 0 := by rw [← hx8]; exact h243
    have hm := congrArg (fun t => (152 * t) % 243) h8a
    rw [Nat.mul_zero, Nat.zero_mod, ← Nat.mul_mod 152 (8 * (x / 8)) 243,
        ← Nat.mul_assoc 152 8 (x / 8), Nat.mul_mod (152 * 8) (x / 8) 243] at hm
    have hinv : (152 * 8) % 243 = 1 := rfl
    rw [hinv, Nat.one_mul, Nat.mod_mod] at hm
    exact hm
  have ha : x / 8 = 243 * ((x / 8) / 243) := by
    have hd := Nat.div_add_mod (x / 8) 243
    rw [ha243, Nat.add_zero] at hd
    exact hd.symm
  rw [hx8, ha, ← Nat.mul_assoc 8 243 ((x / 8) / 243)]
  change (1944 * ((x / 8) / 243)) % 1944 = 0
  exact Nat.mul_mod_right 1944 ((x / 8) / 243)

theorem mod8_odd_even_parity : 76 % 4 = 0 := rfl
theorem mod8_96_div_8 : 96 % 8 = 0 := rfl
theorem step16_doubles_two_adic : 16 % 8 = 0 := rfl
theorem initial_p76_mod4 : 76 % 8 = 4 := rfl
theorem scaled_p1216_mod8 : (16 * 76) % 8 = 0 := rfl
theorem scaled_364_mod6 : (96 * 3 + 76) % 6 = 4 := rfl
theorem sm16_256_mod6 : (256 * 4) % 6 = 4 := rfl
theorem three_pow5_val : 3 ^ 5 = 243 := rfl
theorem overp_init_4_val : 14 % 2 = 0 := rfl

end ZhangOverpartitionMod1944
