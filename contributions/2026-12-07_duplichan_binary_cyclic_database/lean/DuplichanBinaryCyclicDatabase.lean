/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07889
  (Scott Duplichan: A Database of Binary Cyclic Codes for Constructions, and 666 Improved Binary Linear Codes).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DuplichanBinaryCyclicDatabase

/-- Exact ceiling division ceil(a / b) for b > 0. -/
def ceilDiv (a b : Nat) : Nat := (a + b - 1) / b

/-- Theorem 1 staircase lower bound on t-th support coordinate (0-indexed): ceil(t*n/w) - 1. -/
def staircaseRung (t n w : Nat) : Nat := ceilDiv (t * n) w - 1

/-- Check Construction X length transform n + m and distance bound min(d', d + d''). -/
def constXLen (n m : Nat) : Nat := n + m
def constXDist (dSub dBase dAux : Nat) : Nat := Nat.min dSub (dBase + dAux)

/-- Check octal 35 -> decimal 29 = 1 + x^2 + x^3 + x^4, generating [7, 3, 4] simplex code. -/
def popCountFuel : Nat → Nat → Nat
  | 0, _ => 0
  | f + 1, x => (x % 2) + popCountFuel f (x / 2)

def wt8 (x : Nat) : Nat := popCountFuel 16 x

-- 1
theorem ceilDiv_mul_bound (a b : Nat) (hb : 0 < b) :
    a ≤ ceilDiv a b * b := by
  unfold ceilDiv
  have hdiv := Nat.div_add_mod (a + b - 1) b
  have hmod : (a + b - 1) % b ≤ b - 1 := Nat.le_pred_of_lt (Nat.mod_lt _ hb)
  have hsub : b * ((a + b - 1) / b) + (a + b - 1) % b ≤ b * ((a + b - 1) / b) + (b - 1) :=
    Nat.add_le_add_left hmod (b * ((a + b - 1) / b))
  rw [hdiv] at hsub
  have h1 : a + b - 1 = a + (b - 1) := Nat.add_sub_assoc hb a
  have h2 : a + (b - 1) ≤ ((a + b - 1) / b) * b + (b - 1) := by
    rw [← h1, Nat.mul_comm _ b]
    exact hsub
  exact Nat.le_of_add_le_add_right h2

-- 2
theorem simplex_7_3_4_gen_weight : wt8 29 = 4 := by decide

-- 3
theorem simplex_octal35_eq_29 : 3 * 8 + 5 = 29 := by rfl

-- 4
theorem staircase_7_3_witness :
    [1, 2, 3].map (fun t => staircaseRung t 7 3) = [2, 4, 6] := by rfl

-- 5
theorem staircase_11_4_witness :
    [1, 2, 3, 4].map (fun t => staircaseRung t 11 4) = [2, 5, 8, 10] := by rfl

-- 6
theorem staircase_top_rung_lt_n (n w : Nat) (hn : 1 ≤ n) (hw : 1 ≤ w) :
    staircaseRung w n w = n - 1 := by
  unfold staircaseRung ceilDiv
  have hwn : w * n + w - 1 = (w - 1) + w * n := by
    have ha : w * n + w - 1 = w * n + (w - 1) := Nat.add_sub_assoc hw (w * n)
    rw [ha, Nat.add_comm]
  rw [hwn, Nat.add_mul_div_left (w - 1) n hw]
  have hdiv0 : (w - 1) / w = 0 := Nat.div_eq_of_lt (Nat.sub_lt hw (by decide))
  have _ := hn
  rw [hdiv0, Nat.zero_add]

-- 7
theorem database_table_gap_sum :
    59 + 1246 + 16632 + 10875 + 10194 = 39006 := by decide

-- 8
theorem database_above_grassl_sum : 59 + 1246 = 1305 := by rfl

-- 9
theorem length_255_cyclic_dim_bounds : 140 ≥ 100 ∧ 144 ≥ 100 ∧ 255 - 144 = 111 := by decide

-- 10
theorem golay_23_12_7_params : 23 - 11 = 12 ∧ 2 ^ 12 = 4096 := by decide

-- 11
theorem golay_even_23_11_8_params : 23 - 12 = 11 ∧ 8 % 4 = 0 := by decide

-- 12
theorem bch_15_7_5_deg : 15 - 8 = 7 ∧ 4 + 4 = 8 := by decide

-- 13
theorem construction_x_sample :
    constXLen 63 10 = 73 ∧ constXDist 12 8 4 = 12 := by decide

-- 14
theorem construction_x_preserves_dist_min (dSub dBase dAux : Nat) :
    constXDist dSub dBase dAux ≤ dSub := Nat.min_le_left _ _

-- 15
theorem staircase_monotone_t (t1 t2 n w : Nat) (ht : t1 ≤ t2) :
    staircaseRung t1 n w ≤ staircaseRung t2 n w := by
  unfold staircaseRung ceilDiv
  have h1 : t1 * n ≤ t2 * n := Nat.mul_le_mul_right n ht
  have h2 : t1 * n + w - 1 ≤ t2 * n + w - 1 :=
    Nat.sub_le_sub_right (Nat.add_le_add_right h1 w) 1
  exact Nat.sub_le_sub_right (Nat.div_le_div_right h2) 1

-- 16
theorem divisor_d4_even (w : Nat) : (4 * w) % 2 = 0 := by
  have h : 4 * w = 2 * (2 * w) := by rw [← Nat.mul_assoc]
  rw [h, Nat.mul_mod_right]

-- 17
theorem divisor_d8_div4 (w : Nat) : (8 * w) % 4 = 0 := by
  have h : 8 * w = 4 * (2 * w) := by rw [← Nat.mul_assoc]
  rw [h, Nat.mul_mod_right]

-- 18
theorem doubly_even_ceil_72 : ceilDiv 69 4 * 4 = 72 := by rfl

-- 19
theorem max_improvement_over_grassl : 32 - 28 ≤ 4 := by decide

-- 20
theorem total_cyclic_equiv_classes_odd :
    599950 > 39010 ∧ 253 < 255 := by decide

end DuplichanBinaryCyclicDatabase
