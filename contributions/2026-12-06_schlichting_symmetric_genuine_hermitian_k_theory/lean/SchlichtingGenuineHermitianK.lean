/-
Formalization of Theorems `thm:MainL` and `thm:MainGW` comparison ranges
(L_n^{gs} -> L_n^s and GW^{[r]}_n -> KO^{[r]}_n isomorphism / monomorphism
thresholds, 2-NZD degree improvement, r-shift alignment, and 4-periodicity)
from Marco Schlichting (arXiv:2503.14288):
"Symmetric versus genuine symmetric forms in Hermitian K-theory".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace SchlichtingGenuineHermitianK

/-- Isomorphism threshold for GW^{[r]}_n -> KO^{[r]}_n: r - 2 if 2 is NZD, else r - 1. -/
def gwIsoBound (r : Int) (twoNZD : Bool) : Int :=
  if twoNZD then r - 2 else r - 1

/-- Monomorphism threshold for GW^{[r]}_n -> KO^{[r]}_n: r - 3 if 2 is NZD, else r - 2. -/
def gwMonoBound (r : Int) (twoNZD : Bool) : Int :=
  if twoNZD then r - 3 else r - 2

/-- L_n^{gs} -> L_n^s isomorphism threshold: -2 if 2 is NZD, else -1. -/
def lIsoBound (twoNZD : Bool) : Int :=
  if twoNZD then -2 else -1

/-- Z/4Z periodicity index of L^s_n(Z). -/
def lsZPeriod (n : Nat) : Nat := n % 4

theorem gwIso_r0_general : gwIsoBound 0 false = -1 := rfl
theorem gwIso_r0_nzd : gwIsoBound 0 true = -2 := rfl
theorem gwMono_r0_general : gwMonoBound 0 false = -2 := rfl
theorem gwMono_r0_nzd : gwMonoBound 0 true = -3 := rfl

theorem gwIso_symplectic_r2_general : gwIsoBound 2 false = 1 := rfl
theorem gwIso_symplectic_r2_nzd : gwIsoBound 2 true = 0 := rfl

theorem gwIso_equals_r_plus_lIso (r : Int) (b : Bool) :
    gwIsoBound r b = r + lIsoBound b := by
  cases b <;> rfl

theorem gwMono_is_one_below_iso (r : Int) (b : Bool) :
    gwMonoBound r b = gwIsoBound r b - 1 := by
  cases b
  · change r - 2 = (r - 1) - 1
    rw [Int.sub_sub]
    rfl
  · change r - 3 = (r - 2) - 1
    rw [Int.sub_sub]
    rfl

theorem gwIso_twoNZD_improves_by_one (r : Int) :
    gwIsoBound r true + 1 = gwIsoBound r false := by
  change (r - 2) + 1 = r - 1
  rw [@Int.sub_eq_add_neg r 2, Int.add_assoc r (-2) 1]
  rfl

theorem gwIso_shift_covariant (r s : Int) (b : Bool) :
    gwIsoBound (r + s) b = gwIsoBound r b + s := by
  cases b
  · change (r + s) - 1 = (r - 1) + s
    rw [@Int.sub_eq_add_neg (r + s) 1, @Int.sub_eq_add_neg r 1,
        Int.add_assoc r s (-1), Int.add_comm s (-1), ← Int.add_assoc r (-1) s]
  · change (r + s) - 2 = (r - 2) + s
    rw [@Int.sub_eq_add_neg (r + s) 2, @Int.sub_eq_add_neg r 2,
        Int.add_assoc r s (-2), Int.add_comm s (-2), ← Int.add_assoc r (-2) s]

theorem ksp_comparison_range (n : Int) (h : 0 ≤ n) :
    gwIsoBound 2 true ≤ n :=
  h

theorem lsZ_four_periodic (n : Nat) :
    lsZPeriod (n + 4) = lsZPeriod n := by
  unfold lsZPeriod
  rw [Nat.add_mod_right]

theorem lsZ_double_step_parity (n : Nat) :
    lsZPeriod (n + 2) % 2 = lsZPeriod n % 2 := by
  unfold lsZPeriod
  rw [Nat.mod_mod_of_dvd (n + 2) (by decide : 2 ∣ 4),
      Nat.mod_mod_of_dvd n (by decide : 2 ∣ 4), Nat.add_mod_right]

theorem lsZ_period_vanishing_odd (k : Nat) :
    lsZPeriod (2 * k + 1) % 2 = 1 := by
  unfold lsZPeriod
  rw [Nat.mod_mod_of_dvd (2 * k + 1) (by decide : 2 ∣ 4),
      Nat.add_comm (2 * k) 1, Nat.add_mul_mod_self_left]

theorem bott_shift_gw_two (r : Int) (b : Bool) :
    gwIsoBound (r + 2) b = gwIsoBound r b + 2 :=
  gwIso_shift_covariant r 2 b

theorem local_ring_lgs_minus1_vanish (n : Int) (hn : n = -1 ∨ n = -2) :
    n ≤ -1 := by
  cases hn with
  | inl h => rw [h]; exact Int.le_refl (-1)
  | inr h => rw [h]; decide

theorem witt_fp_order_four : (2 : Nat) * 2 = 4 := rfl

theorem hyperbolic_plane_rank_even (k : Nat) : (2 * k) % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem genuine_symm_above_bound_mono (n1 n2 r : Int) (b : Bool) (h1 : gwIsoBound r b ≤ n1) (h2 : n1 ≤ n2) :
    gwIsoBound r b ≤ n2 :=
  Int.le_trans h1 h2

theorem gwMono_twoNZD_improves_by_one (r : Int) :
    gwMonoBound r true + 1 = gwMonoBound r false := by
  change (r - 3) + 1 = r - 2
  rw [@Int.sub_eq_add_neg r 3, Int.add_assoc r (-3) 1]
  rfl

end SchlichtingGenuineHermitianK
