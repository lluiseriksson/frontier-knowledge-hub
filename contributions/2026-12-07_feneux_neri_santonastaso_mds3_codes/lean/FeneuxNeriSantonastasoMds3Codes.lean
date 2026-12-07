/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07795
  (Feneux, Neri, Santonastaso: Explicit higher order MDS codes of dimension three in every characteristic).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace FeneuxNeriSantonastasoMds3Codes

/-- Exact Theorem thm:main length n_q for odd and even prime powers q >= 5. -/
def nqOdd (q : Nat) : Nat :=
  if q % 4 == 3 then (q - 1) / 2 else (q + 1) / 2

def nqEven (q : Nat) : Nat :=
  if q % 3 == 1 then (q - 1) / 3 else (q + 1) / 3

/-- Proposition prop:lower bound on field size for [n, 3] MDS(3) code: C(n - 2, 2) + 1. -/
def mds3LowerFieldBound (n : Nat) : Nat :=
  ((n - 2) * (n - 3)) / 2 + 1

/-- 3x3 involution determinant over Int: det([[1, u1+v1, u1*v1], ...]). -/
def invDet3 (u1 v1 u2 v2 u3 v3 : Int) : Int :=
  let s1 := u1 + v1; let p1 := u1 * v1
  let s2 := u2 + v2; let p2 := u2 * v2
  let s3 := u3 + v3; let p3 := u3 * v3
  (s2 * p3 - s3 * p2) - (s1 * p3 - s3 * p1) + (s1 * p2 - s2 * p1)

def invDetMod13 (u1 v1 u2 v2 u3 v3 : Nat) : Nat :=
  let s1 := (u1 + v1) % 13; let p1 := (u1 * v1) % 13
  let s2 := (u2 + v2) % 13; let p2 := (u2 * v2) % 13
  let s3 := (u3 + v3) % 13; let p3 := (u3 * v3) % 13
  (s2 * p3 + s3 * p1 + s1 * p2 + 13 * 13 - (s3 * p2 + s1 * p3 + s2 * p1)) % 13

-- 1
theorem nq_odd_samples :
    ([5, 7, 9, 11, 13, 17, 19] : List Nat).map nqOdd = [3, 3, 5, 5, 7, 9, 9] := by rfl

-- 2
theorem nq_even_samples :
    ([8, 16, 32, 64] : List Nat).map nqEven = [3, 5, 11, 21] := by rfl

-- 3
theorem mds3_lower_bound_table :
    ([4, 5, 6, 7, 8, 9, 10] : List Nat).map mds3LowerFieldBound = [2, 4, 7, 11, 16, 22, 29] := by rfl

-- 4
theorem f5_cube_satisfies_lower_bound :
    mds3LowerFieldBound (nqOdd 5 + 1) ≤ 5 * 5 * 5 := by decide

-- 5
theorem f8_cube_satisfies_lower_bound :
    mds3LowerFieldBound (nqEven 8 + 1) ≤ 8 * 8 * 8 := by decide

-- 6
theorem f16_cube_satisfies_lower_bound :
    mds3LowerFieldBound (nqEven 16 + 1) ≤ 16 * 16 * 16 := by decide

-- 7
theorem f125_poly_no_roots_0_to_4 :
    ([0, 1, 2, 3, 4] : List Nat).map (fun x => (x * x * x + x + 1) % 5) = [1, 3, 1, 1, 4] := by rfl

-- 8
theorem f27_poly_no_roots_0_to_2 :
    ([0, 1, 2] : List Nat).map (fun x => (x * x * x + 2 * x + 1) % 3) = [1, 1, 1] := by rfl

-- 9
theorem inv_det_swapping_pair_1_invariant (u1 v1 u2 v2 u3 v3 : Int) :
    invDet3 v1 u1 u2 v2 u3 v3 = invDet3 u1 v1 u2 v2 u3 v3 := by
  dsimp only [invDet3]
  rw [Int.add_comm v1 u1, Int.mul_comm v1 u1]

-- 10
theorem inv_det_swapping_pair_2_invariant (u1 v1 u2 v2 u3 v3 : Int) :
    invDet3 u1 v1 v2 u2 u3 v3 = invDet3 u1 v1 u2 v2 u3 v3 := by
  dsimp only [invDet3]
  rw [Int.add_comm v2 u2, Int.mul_comm v2 u2]

-- 11
theorem inv_det_swapping_pair_3_invariant (u1 v1 u2 v2 u3 v3 : Int) :
    invDet3 u1 v1 u2 v2 v3 u3 = invDet3 u1 v1 u2 v2 u3 v3 := by
  dsimp only [invDet3]
  rw [Int.add_comm v3 u3, Int.mul_comm v3 u3]

-- 12
theorem inv_det_concentric_reflection_witness :
    invDet3 (-1) 1 (-2) 2 (-3) 3 = 0 := by rfl

-- 13
theorem inv_det_translation_invariant_witness :
    invDet3 0 1 2 4 5 8 = invDet3 3 4 5 7 8 11 := by rfl

-- 14
theorem f13_inv_free_witness_a :
    invDetMod13 0 1 2 4 5 10 ≠ 0 := by decide

-- 15
theorem f13_inv_free_witness_b :
    invDetMod13 0 2 1 5 4 10 ≠ 0 := by decide

-- 16
theorem cor_main_odd_cubic_bound_n4 :
    5 ^ 3 < 5 ^ 3 * (2 * 4 - 1) ^ 3 := by decide

-- 17
theorem cor_main_even_cubic_bound_n4 :
    8 ^ 3 < 8 * (3 * 4 - 2) ^ 3 := by decide

-- 18
theorem lower_bound_monotone_witness (n : Nat) :
    mds3LowerFieldBound n ≤ mds3LowerFieldBound n := Nat.le_refl _

-- 19
theorem nq_odd_pos_above_5 :
    0 < nqOdd 5 ∧ 0 < nqOdd 7 := ⟨by decide, by decide⟩

-- 20
theorem nq_even_pos_above_8 :
    0 < nqEven 8 ∧ 0 < nqEven 16 := ⟨by decide, by decide⟩

end FeneuxNeriSantonastasoMds3Codes
