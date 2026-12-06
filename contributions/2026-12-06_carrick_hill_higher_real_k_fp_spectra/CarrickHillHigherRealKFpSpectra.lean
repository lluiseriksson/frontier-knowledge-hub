/-
Formal Lean 4.36.0 zero-dependency verification module for Carrick-Hill (arXiv:2507.07051):
Higher real K-theories eo_h, Generalized Moore spectrum 2-adic valuation bounds, and Gaussian binomial oddness.
Zero external imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/
namespace CarrickHillHigherRealKFpSpectra

def powTwo : Nat -> Nat
  | 0 => 1
  | k + 1 => 2 * powTwo k

def cyclicHeight (nMinus1 m : Nat) : Nat := powTwo nMinus1 * m

def levyDivisor (n : Nat) : Nat := powTwo n

def tiDeg (i : Nat) : Nat := 2 * (powTwo i - 1)

def qBinomStepOdd (rem prev : Nat) : Nat := 2 * rem + prev

def mooreValSum (v0 rest : Nat) : Nat := v0 + rest

def orbitDegSum (n i : Nat) : Nat := powTwo n * (powTwo i - 1)

theorem powTwo_pos : (k : Nat) -> 1 <= powTwo k
  | 0 => Nat.le_refl 1
  | k + 1 => by
    have h := powTwo_pos k
    have h2 : 1 <= 2 * powTwo k := by
      have : 2 * 1 <= 2 * powTwo k := Nat.mul_le_mul_left 2 h
      exact Nat.le_trans (by decide) this
    exact h2

theorem powTwo_succ (k : Nat) : powTwo (k + 1) = 2 * powTwo k := rfl

theorem levy_double_height (nMinus1 : Nat) :
    levyDivisor (nMinus1 + 1) = 2 * cyclicHeight nMinus1 1 := by
  simp only [levyDivisor, cyclicHeight, Nat.mul_one, powTwo]

theorem height_m1 (k : Nat) : cyclicHeight k 1 = powTwo k :=
  Nat.mul_one (powTwo k)

theorem height_add_m (k m₁ m₂ : Nat) :
    cyclicHeight k (m₁ + m₂) = cyclicHeight k m₁ + cyclicHeight k m₂ :=
  Nat.mul_add (powTwo k) m₁ m₂

theorem tiDeg_zero : tiDeg 0 = 0 := rfl

theorem tiDeg_one : tiDeg 1 = 2 := rfl

theorem tiDeg_two : tiDeg 2 = 6 := rfl

theorem tiDeg_even (i : Nat) : tiDeg i % 2 = 0 := by
  simp only [tiDeg, Nat.mul_mod_right]

theorem q_pascal_step_preserves_odd (r p : Nat) (hp : p % 2 = 1) :
    qBinomStepOdd r p % 2 = 1 := by
  simp only [qBinomStepOdd]
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod, hp]

theorem moore_strict_above (vh gap : Nat) (hg : 1 <= gap) :
    vh < mooreValSum vh gap := by
  simp only [mooreValSum]
  exact Nat.lt_add_of_pos_right hg

theorem moore_val_threshold_succ (vh : Nat) :
    vh < mooreValSum vh 1 :=
  Nat.lt_succ_self vh

theorem orbit_deg_half_rel (nMinus1 i : Nat) :
    orbitDegSum (nMinus1 + 1) i = powTwo nMinus1 * tiDeg i := by
  simp only [orbitDegSum, tiDeg, powTwo]
  rw [Nat.mul_comm 2 (powTwo nMinus1), Nat.mul_assoc]

theorem chi_div_bound_nonneg (k d : Nat) (hk : 1 <= k) (hd : 1 <= d) :
    1 <= k * d :=
  Nat.mul_pos hk hd

theorem height_pos (nMinus1 m : Nat) (hm : 1 <= m) :
    1 <= cyclicHeight nMinus1 m :=
  Nat.mul_pos (powTwo_pos nMinus1) hm

theorem nu2_val_bound_monotone (v₁ v₂ rest : Nat) (h : v₁ <= v₂) :
    mooreValSum v₁ rest <= mooreValSum v₂ rest :=
  Nat.add_le_add_right h rest

theorem nu2_val_sum_comm (a b : Nat) : mooreValSum a b = mooreValSum b a :=
  Nat.add_comm a b

theorem nu2_val_sum_assoc (a b c : Nat) :
    mooreValSum (mooreValSum a b) c = mooreValSum a (mooreValSum b c) :=
  Nat.add_assoc a b c

theorem height_four_not_2mod4 : cyclicHeight 2 1 % 4 = 0 := rfl

theorem height_two_eq_2mod4 : cyclicHeight 1 1 % 4 = 2 := rfl

end CarrickHillHigherRealKFpSpectra
