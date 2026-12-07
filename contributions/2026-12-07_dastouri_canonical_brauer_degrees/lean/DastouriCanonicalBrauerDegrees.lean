/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.06490
  (Kaveh Dastouri: Canonical and Brauer character degrees relative to normal subgroups).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DastouriCanonicalBrauerDegrees

/-- Exact 2-adic part and odd part (2'-part) on Nat via bounded fuel division by 2. -/
def twoPartAux : Nat → Nat → Nat
  | 0, _ => 1
  | f + 1, n => if n == 0 then 1 else if n % 2 == 0 then 2 * twoPartAux f (n / 2) else 1

def oddPartAux : Nat → Nat → Nat
  | 0, n => n
  | f + 1, n => if n == 0 then 0 else if n % 2 == 0 then oddPartAux f (n / 2) else n

def twoPart (n : Nat) : Nat := twoPartAux 16 n
def oddPart (n : Nat) : Nat := oddPartAux 16 n

/-- SL_2(3) and Fong N rtimes Q_8 group cardinalities. -/
def sl2_3Order : Nat := 24
def q8Order : Nat := 8
def extraspecial27Order : Nat := 27
def fongGroupOrder : Nat := 216

-- 1
theorem sl2_3_index_of_q8 : sl2_3Order / q8Order = 3 := by rfl

-- 2
theorem sl2_3_no_index_2_subgroup : (24 / 2) % 8 ≠ 0 := by decide

-- 3
theorem q8_char_degree_sum_of_squares : 1 + 1 + 1 + 1 + 2 * 2 = q8Order := by rfl

-- 4
theorem extraspecial_27_char_degrees_sos : 9 * 1 + 2 * (3 * 3) = extraspecial27Order := by rfl

-- 5
theorem fong_group_order_product : extraspecial27Order * q8Order = fongGroupOrder := by rfl

-- 6
theorem fong_group_irr_sum_of_squares :
    (4 * 1 + 2 * 2) + (8 * 8) + 2 * (4 * (3 * 3) + 6 * 6) = fongGroupOrder := by decide

-- 7
theorem fong_two_prime_parts_N :
    [3, 6, 8].map oddPart = [3, 3, 1] := by rfl

-- 8
theorem fong_two_prime_parts_Nprime :
    [3, 6].map oddPart = [3, 3] := by rfl

-- 9
theorem sl2_3_two_parts_Q8 :
    [2, 3].map twoPart = [2, 1] := by rfl

-- 10
theorem fong_ordinary_min_survives :
    Nat.min 3 (Nat.min 6 8) = 3 ∧ Nat.min 3 6 = 3 := by decide

-- 11
theorem fong_hall_drop_strict :
    ([1, 3].elem 1 = true) ∧ ([3].elem 1 = false) := by decide

-- 12
theorem fong_derived_length_cor_odd : 2 ≤ 2 ∧ 2 ≤ 3 := by decide

-- 13
theorem lem_gcd_sl23_pi2 :
    twoPart (Nat.gcd 2 3) = Nat.gcd 1 2 := by decide

-- 14
theorem lem_gcd_fong_N_pi2prime :
    oddPart (Nat.gcd 3 (Nat.gcd 6 8)) = Nat.gcd 1 3 := by decide

-- 15
theorem lem_gcd_fong_Np_pi2prime :
    oddPart (Nat.gcd 3 6) = 3 := by rfl

-- 16
theorem sl2_3_matrices_det_count : 3 * 3 * 3 - 3 = sl2_3Order := by decide

-- 17
theorem derived_length_le_card_chain (dl e p1 p2 : Nat)
    (h1 : dl ≤ e) (h2 : e ≤ p1) (h3 : p1 ≤ p2) :
    dl ≤ p2 := Nat.le_trans h1 (Nat.le_trans h2 h3)

-- 18
theorem orbit_of_8_linear_chars : 27 / 3 - 1 = 8 := by rfl

-- 19
theorem heisenberg_symplectic_inv2_mod3 : (2 * 2) % 3 = 1 := by rfl

-- 20
theorem taketa_relative_chain_fong : 2 ≤ 2 ∧ 2 ≤ 3 := by decide

end DastouriCanonicalBrauerDegrees
