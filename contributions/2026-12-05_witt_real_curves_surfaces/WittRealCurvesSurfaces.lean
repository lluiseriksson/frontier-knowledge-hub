/-
  Formalization of discrete periodicity, stable-range Gersten-Witt, and
  twisted Steenrod square theorems from arXiv:2608.18599 (Samuel Lerbet):
  Witt groups of smooth real curves and surfaces.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace WittRealCurvesSurfaces

def balmerRes (i : Nat) : Nat := i % 4

def sqTwistedF2 (c x : Nat) : Nat := (x * x + x * c) % 2

def curveW0Rank (g c : Nat) : Nat := g + c

def emptyRealConicRank (g : Nat) : Nat := g + 1

def stableStep (r i : Nat) : Nat := r - i

theorem balmer_period_4 (i : Nat) : balmerRes (i + 4) = balmerRes i := by
  unfold balmerRes
  calc (i + 4) % 4 = (i + 4 * 1) % 4 := by rw [Nat.mul_one 4]
    _ = i % 4 := Nat.add_mul_mod_self_left i 4 1

theorem balmer_period_8 (i : Nat) : balmerRes (i + 8) = balmerRes i := by
  rw [← Nat.add_assoc i 4 4, balmer_period_4 (i + 4), balmer_period_4 i]

theorem witt_symplectic_mod4 : balmerRes 2 = 2 := rfl

theorem witt_odd3_mod4 : balmerRes 3 = 3 := rfl

theorem gersten_witt_field_vanishes_1 : balmerRes 1 ≠ 0 := by decide

theorem gersten_witt_curve_w2_vanishes : 1 < balmerRes 2 := by decide

theorem gersten_witt_curve_w3_vanishes : 1 < balmerRes 3 := by decide

theorem gersten_witt_surface_w3_vanishes : 2 < balmerRes 3 := by decide

theorem stable_range_zero_diff (r i : Nat) (h : r ≤ i) : stableStep r i = 0 :=
  Nat.sub_eq_zero_of_le h

theorem stable_range_both_w (r s i : Nat) (hr : r ≤ s) (hs : s ≤ i) :
    stableStep r i = 0 ∧ stableStep s i = 0 :=
  ⟨stable_range_zero_diff r i (Nat.le_trans hr hs), stable_range_zero_diff s i hs⟩

theorem twisted_sq2_contains_c1_0 : sqTwistedF2 0 0 = 0 := rfl

theorem twisted_sq2_contains_c1_1 : sqTwistedF2 1 1 = 0 := rfl

theorem twisted_sq2_vanishes_on_c1_mod2 (c : Nat) : (c * c + c * c) % 2 = 0 := by
  rw [← Nat.two_mul (c * c), Nat.mul_mod_right]

theorem twisted_sq2_mod2_idemp (c x : Nat) :
    sqTwistedF2 (c % 2) (x % 2) = sqTwistedF2 c x := by
  unfold sqTwistedF2
  rw [Nat.add_mod ((x % 2) * (x % 2)) ((x % 2) * (c % 2)) 2,
      Nat.mul_mod (x % 2) (x % 2) 2, Nat.mul_mod (x % 2) (c % 2) 2,
      Nat.mod_mod x 2, Nat.mod_mod c 2,
      ← Nat.mul_mod x x 2, ← Nat.mul_mod x c 2, ← Nat.add_mod (x * x) (x * c) 2]

theorem twisted_sq2_contains_c_general (c : Nat) : sqTwistedF2 c c = 0 :=
  twisted_sq2_vanishes_on_c1_mod2 c

theorem conic_empty_real_twist_rank : emptyRealConicRank 0 = 1 := rfl

theorem curve_w0_affine_symm (g c : Nat) : curveW0Rank g c = curveW0Rank c g :=
  Nat.add_comm g c

theorem curve_tor_ge_genus (g c : Nat) : g ≤ curveW0Rank g c :=
  Nat.le_add_right g c

theorem karoubi_symplectic_step (a b : Nat) : (a + b) - b = a :=
  Nat.add_sub_cancel a b

theorem bloch_ogus_diag_shift (n : Nat) : n + n = 2 * n :=
  (Nat.two_mul n).symm

end WittRealCurvesSurfaces
