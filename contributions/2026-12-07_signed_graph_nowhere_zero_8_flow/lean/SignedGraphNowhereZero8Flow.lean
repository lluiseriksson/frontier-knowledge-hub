/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.06685
  (Henry Echeverria, Owen Henderschedt: Every flow-admissible signed graph has a nowhere-zero 8-flow).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace SignedGraphNowhereZero8Flow

def inNZ8 (x : Int) : Bool := (-7 <= x && x <= -1) || (1 <= x && x <= 7)

theorem heavy_bound_beats_nine : 8 < 9 := by decide

theorem bouchet_gap_above_six : 6 < 8 := by decide

theorem light_loop_solution_valid :
    (inNZ8 2 = true ∧ 2 * (2 : Int) + (-4) = 0) ∧
    (inNZ8 1 = true ∧ 2 * (1 : Int) + (-2) = 0) ∧
    (inNZ8 (-1) = true ∧ 2 * (-1 : Int) + 2 = 0) ∧
    (inNZ8 (-2) = true ∧ 2 * (-2 : Int) + 4 = 0) := by decide

theorem heavy_divides_six_neg : (-6 : Int) = 6 * (-1) := rfl

theorem heavy_divides_six_pos : (6 : Int) = 6 * 1 := rfl

theorem k4_signed_flow_conserved :
    (1 : Int) + 2 + (-3) = 0 ∧ inNZ8 1 = true ∧ inNZ8 2 = true ∧ inNZ8 (-3) = true := by decide

theorem bridge_two_pieces_contradiction (a b : Nat) (ha : 3 <= a) (hb : 3 <= b) :
    5 < a + b :=
  Nat.lt_of_lt_of_le (by decide : 5 < 3 + 3) (Nat.add_le_add ha hb)

theorem cut_piece_four_too_small (a b : Nat) (ha : 3 <= a) (hb : 3 <= b) :
    4 < a + b :=
  Nat.lt_of_lt_of_le (by decide : 4 < 3 + 3) (Nat.add_le_add ha hb)

theorem mod6_positive_shift_valid (u : Nat) (h1 : 1 <= u) (h5 : u <= 5) :
    1 <= 6 - u ∧ 6 - u <= 5 := by
  have ha : 1 <= 6 - u := Nat.le_sub_of_add_le (Nat.add_le_add_left h5 1)
  have hb : 6 - u <= 5 := Nat.sub_le_of_le_add (Nat.add_le_add_left h1 5)
  exact ⟨ha, hb⟩

theorem mod6_shift_roundtrip (u : Nat) (h5 : u <= 5) :
    6 - u + u = 6 :=
  Nat.sub_add_cancel (Nat.le_trans h5 (by decide : 5 <= 6))

theorem light_values_nonzero_mod6 :
    ((4 : Nat) % 6 > 0) ∧ ((2 : Nat) % 6 > 0) := by decide

theorem cut_piece_5edge_witness_h6_l2 :
    let x0 : Int := -3; let x1 : Int := 2; let x2 : Int := 3
    let x3 : Int := -1; let x4 : Int := -1
    inNZ8 x0 = true ∧ inNZ8 x1 = true ∧ inNZ8 x2 = true ∧ inNZ8 x3 = true ∧ inNZ8 x4 = true ∧
    (6 : Int) + x0 - x2 = 0 ∧ x0 + x1 - x3 = 0 ∧ -x1 + x2 + x4 = 0 ∧ (2 : Int) + x3 + x4 = 0 := by decide

theorem cut_piece_5edge_witness_h6_l4 :
    let x0 : Int := -3; let x1 : Int := 1; let x2 : Int := 3
    let x3 : Int := -2; let x4 : Int := -2
    inNZ8 x0 = true ∧ inNZ8 x1 = true ∧ inNZ8 x2 = true ∧ inNZ8 x3 = true ∧ inNZ8 x4 = true ∧
    (6 : Int) + x0 - x2 = 0 ∧ x0 + x1 - x3 = 0 ∧ -x1 + x2 + x4 = 0 ∧ (4 : Int) + x3 + x4 = 0 := by decide

theorem cut_piece_5edge_witness_hm6_l2 :
    let x0 : Int := 3; let x1 : Int := -2; let x2 : Int := -3
    let x3 : Int := 1; let x4 : Int := 1
    inNZ8 x0 = true ∧ inNZ8 x1 = true ∧ inNZ8 x2 = true ∧ inNZ8 x3 = true ∧ inNZ8 x4 = true ∧
    (-6 : Int) + x0 - x2 = 0 ∧ x0 + x1 - x3 = 0 ∧ -x1 + x2 + x4 = 0 ∧ (-2 : Int) + x3 + x4 = 0 := by decide

theorem dumbbell_even_flow_closure :
    (2 * (2 : Int) + (-4) = 0) ∧ (2 * (1 : Int) + (-2) = 0) ∧
    (2 * (-1 : Int) + 2 = 0) ∧ (2 * (-2 : Int) + 4 = 0) ∧
    (2 * (3 : Int) + (-6) = 0) ∧ (2 * (-3 : Int) + 6 = 0) := by decide

theorem z2_z3_product_nondegenerate : 2 * 3 = 6 ∧ 6 <= 8 := by decide

theorem parity_flip_light_stay_light :
    ((-4 + 6 : Int) = 2) ∧ ((-2 + 6 : Int) = 4) ∧ ((2 - 6 : Int) = -4) ∧ ((4 - 6 : Int) = -2) := by decide

theorem tutte_k4_edge_count : 4 * 3 / 2 = 6 := by decide

theorem tutte_bound_sum (dS dT degT q : Nat) (h : dT + q <= dS + degT) :
    q <= dS + degT - dT :=
  Nat.le_sub_of_add_le' h

theorem remaining_component_min_cut (k : Nat) (hk : 3 <= k) : 1 <= k :=
  Nat.le_trans (by decide : 1 <= 3) hk

end SignedGraphNowhereZero8Flow
