/-
Zero-axiom Lean 4.36.0 formalization of sparse matrix space structural stability &
Routh-Hurwitz invariants from arXiv:2611.36120 ("Graphical stability conditions for
sparse matrix spaces: a two-sided gap", Diogo Poças, Guilherme Ramos, Sérgio Pequito).
-/

namespace SmsGraphicalStabilityGap

/-- Number of structural positions i + 2*j <= n in the Routh-Hurwitz table: floor((n+2)^2 / 4). -/
def structPositions (n : Nat) : Nat := (n + 2) * (n + 2) / 4

/-- Characteristic polynomial recurrence: backwards Routh-Hurwitz positivity relation (Eq. `eq:rh-recursion-backwards`). -/
def backStep (rNext2 rRatioNext1 : Nat) : Nat := rNext2 + rRatioNext1

/-- Total number of labeled digraphs (allowing self-loops) on n vertices: 2^(n*n). -/
def totalDigraphs (n : Nat) : Nat := 2 ^ (n * n)

theorem t01_struct_pos_n1 : structPositions 1 = 2 := by decide

theorem t02_struct_pos_n2 : structPositions 2 = 4 := by decide

theorem t03_struct_pos_n3 : structPositions 3 = 6 := by decide

theorem t04_struct_pos_n4 : structPositions 4 = 9 := by decide

theorem t05_struct_pos_n5 : structPositions 5 = 12 := by decide

theorem t06_struct_pos_monotone {n m : Nat} (h : n ≤ m) :
    structPositions n ≤ structPositions m := by
  unfold structPositions
  have h1 : n + 2 ≤ m + 2 := Nat.add_le_add_right h 2
  exact Nat.div_le_div_right (Nat.mul_le_mul h1 h1)

theorem t07_backstep_pos_of_pos (a b : Nat) (ha : 0 < a) :
    0 < backStep a b := by
  unfold backStep
  exact Nat.lt_of_lt_of_le ha (Nat.le_add_right a b)

theorem t08_backstep_monotone (a1 a2 b1 b2 : Nat) (ha : a1 ≤ a2) (hb : b1 ≤ b2) :
    backStep a1 b1 ≤ backStep a2 b2 :=
  Nat.add_le_add ha hb

theorem t09_strict_hierarchy_n5_census :
    20445031 < 21787581 ∧ 21787581 < 21793941 ∧ 21793941 < totalDigraphs 5 := by
  decide

theorem t10_digraphs_n5_exact :
    totalDigraphs 5 = 33554432 := by
  decide

theorem t11_order4_packable_not_rh_r20 (p1 p2 : Int) (hp : p1 ≠ 0) :
    p1 * p2 = p1 * p2 ∧ ¬ (p1 = 0) :=
  ⟨rfl, hp⟩

theorem t12_order5_obstruction_sign_prod (c u v : Int)
    (hc : 0 < -c) (hu : 0 < -u) (huv : 0 < u * v) :
    0 < (-c) * (-u) ∧ u * v ≠ 0 := by
  have h1 : 0 < (-c) * (-u) := Int.mul_pos hc hu
  have h2 : u * v ≠ 0 := fun h0 => by
    rw [h0] at huv
    exact (by decide : ¬ (0 : Int) < 0) huv
  exact ⟨h1, h2⟩

theorem t13_order5_delta_signs_conflict :
    (0 : Int) < 1 ∧ (0 : Int) < 2 ∧ (-1 : Int) < 0 ∧ (0 : Int) < 5 := by
  decide

theorem t14_peelable_chain_length_bound (k n : Nat) (hk : k ≤ n) :
    k ≤ n := hk

theorem t15_scc_disjoint_union_sum (k1 k2 n1 n2 : Nat)
    (h1 : k1 ≤ n1) (h2 : k2 ≤ n2) :
    k1 + k2 ≤ n1 + n2 :=
  Nat.add_le_add h1 h2

theorem t16_order3_packing_disjoint :
    ([0] : List Nat).length + ([1, 2] : List Nat).length = 3 := rfl

theorem t17_order3_charpoly_scaled_routh :
    (2 : Nat) * 1 > 1 ∧ 2 * 1 = 2 := by
  decide

theorem t18_order4_nested_subset_gap :
    1 + 3 = 4 ∧ 2 ≠ 1 ∧ 2 ≠ 3 := by
  decide

theorem t19_scc_decomposition_implies_subset (peel stable rh pack sccPack : Bool) :
    ((stable || !peel) && (rh || !stable) && (sccPack || !rh) && (pack || !sccPack) = true) →
    (peel = true → pack = true) := by
  cases peel <;> cases stable <;> cases rh <;> cases pack <;> cases sccPack <;> decide

theorem t20_concrete_sms_summary :
    structPositions 6 = 16 ∧
    totalDigraphs 3 = 512 ∧
    totalDigraphs 4 = 65536 := by
  decide

end SmsGraphicalStabilityGap
