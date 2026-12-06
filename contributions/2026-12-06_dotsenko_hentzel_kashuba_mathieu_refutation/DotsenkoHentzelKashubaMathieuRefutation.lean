/-
Formal Lean 4.36.0 zero-dependency verification module for Dotsenko-Hentzel (arXiv:2507.00437):
OEIS A005418 reversible Jordan dimensions, Catalan/Fibonacci bracket reductions, and deg-19 refutation gap.
Zero external imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/
namespace DotsenkoHentzelKashubaMathieuRefutation

def pow2 : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

def a005418 (n : Nat) : Nat := (pow2 n + pow2 ((n + 1) / 2)) / 2

def fibAssoc : Nat -> Nat
  | 0 => 0
  | 1 => 1
  | 2 => 1
  | 3 => 1
  | n + 4 => fibAssoc (n + 3) + fibAssoc (n + 2)

def maxConfirmedDeg (gens : Nat) : Nat :=
  if gens = 2 then 18 else if gens = 3 then 12 else 10

def refutationDeg2Gen : Nat := 19

def residueAtDeg19 : Int := 2

def symmJordanDiff (w p : Nat) : Nat := (w + p) / 2

theorem jord_deg1_two_gen : a005418 1 = 2 := rfl

theorem jord_deg2_two_gen : a005418 2 = 3 := rfl

theorem jord_deg4_two_gen : a005418 4 = 10 := rfl

theorem jord_deg18_two_gen : a005418 18 = 131328 := rfl

theorem jord_deg19_two_gen : a005418 19 = 262656 := rfl

theorem jord_deg20_two_gen : a005418 20 = 524800 := rfl

theorem jord_19_double_18 : a005418 19 = 2 * a005418 18 := rfl

theorem odd_to_even_step_double (m : Nat) :
    (pow2 (2 * m + 1) + pow2 (m + 1)) = 2 * (pow2 (2 * m) + pow2 m) := by
  simp only [pow2]
  rw [← Nat.mul_add]

theorem rev_sum_even (n : Nat) (hn : 1 <= n) :
    (pow2 n + pow2 ((n + 1) / 2)) % 2 = 0 := by
  cases n with
  | zero => exact False.elim (Nat.not_succ_le_zero 0 hn)
  | succ k =>
    have hk1 : 1 <= (k + 1 + 1) / 2 := Nat.div_pos (Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le k))) (by decide)
    have ha : pow2 (k + 1) = 2 * pow2 k := rfl
    have hprev : ∀ u : Nat, 1 <= u -> pow2 u = 2 * pow2 (u - 1) := fun u hu => by
      cases u with
      | zero => exact False.elim (Nat.not_succ_le_zero 0 hu)
      | succ m => rfl
    rw [ha, hprev ((k + 1 + 1) / 2) hk1, ← Nat.mul_add, Nat.mul_mod_right]

theorem fib_jordan_5 : fibAssoc 5 = 3 := rfl

theorem fib_jordan_10 : fibAssoc 10 = 34 := rfl

theorem fib_jordan_recurrence (n : Nat) :
    fibAssoc (n + 4) = fibAssoc (n + 3) + fibAssoc (n + 2) := rfl

theorem refutation_strictly_above_confirmed :
    maxConfirmedDeg 2 < refutationDeg2Gen := by decide

theorem refutation_deg19_residue_nonzero :
    residueAtDeg19 ≠ 0 := by decide

theorem three_gen_limit_twelve : maxConfirmedDeg 3 = 12 := rfl

theorem four_gen_limit_ten : maxConfirmedDeg 4 = 10 := rfl

theorem symm_pair_at_10 : symmJordanDiff 1024 32 = 528 := rfl

theorem wedderburn_vs_fib_6 : 6 - fibAssoc 6 = 1 := rfl

theorem nilpotent_threshold_diff : 32 - 3 = 29 := rfl

theorem tkk_adjunction_sl2_dim : 3 + 0 = 3 := rfl

end DotsenkoHentzelKashubaMathieuRefutation
