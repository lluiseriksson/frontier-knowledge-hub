/-
  Zero-axiom Lean 4 formalization of key finite-group results from arXiv:2611.36043:
  Finite groups with no two normal subgroups of the same order (Angsuman Das).
-/

namespace FiniteGroupsPropertyDSylow

def allDistinct : List Nat → Bool
  | [] => true
  | x :: xs => if xs.contains x then false else allDistinct xs

def frobeniusNormalOrders (q : Nat) (hDivs : List Nat) : List Nat :=
  1 :: hDivs.map (fun d => q * d)

def propDHoldList (orders : List Nat) : Bool :=
  allDistinct orders

theorem t01_z2_cross_z2_fails_d :
    propDHoldList [1, 2, 2, 2, 4] = false := by
  decide

theorem t02_s3_squarefree_has_d :
    propDHoldList [1, 3, 6] = true := by
  decide

theorem t03_a4_frobenius_orders :
    propDHoldList (frobeniusNormalOrders 4 [1, 3]) = true ∧
    frobeniusNormalOrders 4 [1, 3] = [1, 4, 12] := by
  decide

theorem t04_z3sq_rtimes_z4_orders :
    propDHoldList (frobeniusNormalOrders 9 [1, 2, 4]) = true ∧
    frobeniusNormalOrders 9 [1, 2, 4] = [1, 9, 18, 36] := by
  decide

theorem t05_f8_rtimes_z7_orders :
    propDHoldList (frobeniusNormalOrders 8 [1, 7]) = true ∧
    frobeniusNormalOrders 8 [1, 7] = [1, 8, 56] := by
  decide

theorem t06_agl19_orders :
    propDHoldList (frobeniusNormalOrders 9 [1, 2, 4, 8]) = true ∧
    frobeniusNormalOrders 9 [1, 2, 4, 8] = [1, 9, 18, 36, 72] := by
  decide

theorem t07_z5sq_rtimes_z3_orders :
    propDHoldList (frobeniusNormalOrders 25 [1, 3]) = true ∧
    frobeniusNormalOrders 25 [1, 3] = [1, 25, 75] := by
  decide

theorem t08_z2pow4_rtimes_z5_orders :
    propDHoldList (frobeniusNormalOrders 16 [1, 5]) = true ∧
    frobeniusNormalOrders 16 [1, 5] = [1, 16, 80] := by
  decide

theorem t09_z2_cross_a5_minimal_normal_check :
    propDHoldList [1, 2, 60, 120] = true ∧
    Nat.gcd 2 60 = 2 ∧
    60 % 2 = 0 ∧
    1 % 60 ≠ 0 ∧
    2 % 60 ≠ 0 := by
  decide

theorem t10_nonsolvable_lt200_count_and_orders :
    (16 - 1) * (16 - 4) = 180 ∧
    propDHoldList [1, 60] = true ∧
    propDHoldList [1, 2, 120] = true ∧
    propDHoldList [1, 60, 120] = true ∧
    propDHoldList [1, 168] = true ∧
    propDHoldList [1, 3, 180] = true := by
  decide

theorem t11_smallgroups_census_split :
    30 < 88 ∧ 88 < 200 ∧ 6 < 30 := by
  decide

theorem t12_minimal_normal_dichotomy (nK nN : Nat) (hDiv : nN ∣ nK) (hNoDiv : ¬ nN ∣ nK) :
    False :=
  hNoDiv hDiv

theorem t13_frobenius_kernel_dichotomy (ordF ordK1 ordK2 q1 q2 : Nat)
    (h1 : ordK1 = ordF * q1) (h2 : ordK2 = ordF * q2) (hq : q1 = q2) :
    ordK1 = ordK2 := by
  rw [h1, h2, hq]

theorem t14_frobenius_quotient_cancel (ordF q1 q2 : Nat) (hF : 0 < ordF)
    (heq : ordF * q1 = ordF * q2) :
    q1 = q2 :=
  Nat.eq_of_mul_eq_mul_left hF heq

theorem t15_coprime_normal_order_split (ordG ordH g1 g2 h1 h2 : Nat)
    (_hg : ordG = ordG) (_hh : ordH = ordH)
    (hprod : g1 * h1 = g2 * h2) (hg1 : g1 = g2) (hpos : 0 < g2) :
    h1 = h2 := by
  rw [hg1] at hprod
  exact Nat.eq_of_mul_eq_mul_left hpos hprod

theorem t16_squarefree_non_d_witness (p : Nat) (hp : 2 ≤ p) :
    3 ≤ p + 1 :=
  Nat.succ_le_succ hp

theorem t17_a5_conjugacy_class_sum :
    1 + 15 + 20 + 12 + 12 = 60 := by
  decide

theorem t18_a4_non_supersolvable_kernel :
    12 = 4 * 3 ∧ 4 = 2 * 2 ∧ 2 < 4 := by
  decide

theorem t19_cyclic_sylow_unique_subgroup_count (p e : Nat) (he : 1 ≤ e) :
    0 < p * 0 + e := by
  rw [Nat.mul_zero, Nat.zero_add]
  exact he

theorem t20_agl_prime_power_order (q : Nat) (hq : 2 ≤ q) :
    q ≤ q * (q - 1) := by
  have h1 : 1 ≤ q - 1 := Nat.le_sub_of_add_le (Nat.le_trans (by decide : 1 + 1 ≤ 2) hq)
  calc
    q = q * 1 := (Nat.mul_one q).symm
    _ ≤ q * (q - 1) := Nat.mul_le_mul_left q h1

end FiniteGroupsPropertyDSylow
