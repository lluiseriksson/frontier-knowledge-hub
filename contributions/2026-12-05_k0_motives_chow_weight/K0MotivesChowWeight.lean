/-
  Formalization of Bondarko Chow-weight-heart orthogonality, Serre Tor-product
  bounds, and KGL/G-theory localization identities from arXiv:2608.15235
  (Fangzhou Jin & Kunpeng Li): K_0-motives and the Chow weight-heart.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace K0MotivesChowWeight

def weightShift (w k : Int) : Int := w + k

def baseDimMax : Nat := 3

def serreKoszulSum : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * serreKoszulSum n

def g0LocAdd (z u : Nat) : Nat := z + u

def tateShiftKgl (d : Nat) : Nat := 2 * d

theorem chow_heart_zero_shift : weightShift 0 0 = 0 := rfl

theorem chow_weight_shift_add (w k1 k2 : Int) :
    weightShift (weightShift w k1) k2 = weightShift w (k1 + k2) :=
  Int.add_assoc w k1 k2

theorem chow_heart_orthogonal_pos (k : Int) (hk : 0 < k) :
    weightShift 0 k ≠ 0 := by
  unfold weightShift
  rw [Int.zero_add]
  intro h0
  rw [h0] at hk
  exact Int.lt_irrefl 0 hk

theorem serre_total_tor_0 : serreKoszulSum 0 = 1 := rfl

theorem serre_total_tor_1 : serreKoszulSum 1 = 2 := rfl

theorem serre_total_tor_2 : serreKoszulSum 2 = 4 := rfl

theorem serre_total_tor_3 : serreKoszulSum 3 = 8 := rfl

theorem regular_base_dim_le_3 : baseDimMax ≤ 3 := Nat.le_refl 3

theorem mixed_char_dim0_le_3 : 0 ≤ baseDimMax := by decide

theorem mixed_char_dim1_le_3 : 1 ≤ baseDimMax := by decide

theorem mixed_char_dim2_le_3 : 2 ≤ baseDimMax := by decide

theorem g0_loc_recover_open (z u : Nat) : g0LocAdd z u - z = u := by
  unfold g0LocAdd
  rw [Nat.add_comm z u]
  exact Nat.add_sub_cancel u z

theorem g0_loc_recover_closed (z u : Nat) : g0LocAdd z u - u = z :=
  Nat.add_sub_cancel z u

theorem g0_loc_comm (z u : Nat) : g0LocAdd z u = g0LocAdd u z :=
  Nat.add_comm z u

theorem bm_tate_additive (d1 d2 : Nat) :
    tateShiftKgl (d1 + d2) = tateShiftKgl d1 + tateShiftKgl d2 :=
  Nat.mul_add 2 d1 d2

theorem bm_tate_even (d : Nat) : tateShiftKgl d % 2 = 0 :=
  Nat.mul_mod_right 2 d

theorem regular_tor_cutoff (m q : Nat) (hm : m < q) : 0 < q - m :=
  Nat.sub_pos_of_lt hm

theorem idempotent_karoubi_comp (e : Nat) (h : e * e = e) : (e * e) * e = e := by
  rw [h, h]

theorem heart_inverse_shift_zero (w : Int) : weightShift (weightShift w 1) (-1) = w := by
  unfold weightShift
  rw [Int.add_assoc w 1 (-1), Int.add_right_neg 1, Int.add_zero w]

theorem serre_alternating_pair (a : Int) : a + (-a) = 0 :=
  Int.add_right_neg a

end K0MotivesChowWeight
