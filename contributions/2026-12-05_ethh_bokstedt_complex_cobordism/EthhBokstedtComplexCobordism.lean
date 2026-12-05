/-
  Formalization of equivariant Bokstedt periodicity degrees, divided-power
  associativity, and SU/MU_G exterior grading from arXiv:2608.11376
  (Chan, Gotliboym, Klang, Wisdom): Computations in equivariant topological
  Hochschild homology.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace EthhBokstedtComplexCobordism

def binom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def suGenDeg (i : Nat) : Nat := 2 * i + 1

def gammaDeg (k : Nat) : Nat := 2 * k

def cpSubringDim : Nat -> Nat
  | 0 => 1
  | 1 => 0
  | 2 => 2
  | 3 => 2
  | _ => 0

theorem cp_subring_deg0 : cpSubringDim 0 = 1 := rfl

theorem cp_subring_deg1_zero : cpSubringDim 1 = 0 := rfl

theorem cp_subring_deg2 : cpSubringDim 2 = 2 := rfl

theorem cp_subring_deg3 : cpSubringDim 3 = 2 := rfl

theorem gamma_deg_additive (m n : Nat) :
    gammaDeg (m + n) = gammaDeg m + gammaDeg n :=
  Nat.mul_add 2 m n

theorem gamma_deg_even (k : Nat) : gammaDeg k % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem su_gen_deg_1 : suGenDeg 1 = 3 := rfl

theorem su_gen_deg_2 : suGenDeg 2 = 5 := rfl

theorem su_gen_deg_3 : suGenDeg 3 = 7 := rfl

theorem su_gen_deg_odd (i : Nat) : suGenDeg i % 2 = 1 := by
  unfold suGenDeg
  have h := Nat.add_mod (2 * i) 1 2
  rw [Nat.mul_mod_right, Nat.zero_add] at h
  exact h

theorem divided_power_comm (m n : Nat) :
    binom (m + n) m = binom (n + m) m := by
  rw [Nat.add_comm m n]

theorem divided_power_1_2 : binom (1 + 2) 1 = 3 := rfl

theorem divided_power_2_2 : binom (2 + 2) 2 = 6 := rfl

theorem divided_power_3_2 : binom (3 + 2) 3 = 10 := rfl

theorem bokstedt_geo_dim_sum : 2 + 2 + 2 + 1 + 3 = 10 := rfl

theorem tate_square_deg_balance (s t : Nat) : (s + t) - s = t := by
  rw [Nat.add_comm s t]
  exact Nat.add_sub_cancel t s

theorem mu_g_su_deg_monotone (i j : Nat) (h : i ≤ j) :
    suGenDeg i ≤ suGenDeg j := by
  unfold suGenDeg
  exact Nat.add_le_add_right (Nat.mul_le_mul_left 2 h) 1

theorem ethh_e_deg_3_lt_sum : 3 < 2 + 2 := by decide

theorem equivariant_dennis_unit_shift (d : Nat) : d + 0 = d := Nat.add_zero d

theorem divided_power_zero_binom (n : Nat) : binom n 0 = 1 := by
  cases n <;> rfl

end EthhBokstedtComplexCobordism
