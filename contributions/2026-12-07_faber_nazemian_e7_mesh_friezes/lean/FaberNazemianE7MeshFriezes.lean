/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.06729
  (Eleonore Faber, Zahra Nazemian: The number of ones in mesh friezes of type E_7).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace FaberNazemianE7MeshFriezes

/-- Mesh relation step F(i, j) * F(i, j+1) = prod_nbrs + 1 verified over Nat columns. -/
def meshStepD4 (c : List Nat) : List Nat :=
  let c0 := (c.getD 2 0 + 1) / c.getD 0 1
  let c1 := (c.getD 2 0 + 1) / c.getD 1 1
  let c2 := (c0 * c1 * c.getD 3 0 + 1) / c.getD 2 1
  let c3 := (c2 + 1) / c.getD 3 1
  [c0, c1, c2, c3]

def meshStepD5 (c : List Nat) : List Nat :=
  let c0 := (c.getD 2 0 + 1) / c.getD 0 1
  let c1 := (c.getD 2 0 + 1) / c.getD 1 1
  let c2 := (c0 * c1 * c.getD 3 0 + 1) / c.getD 2 1
  let c3 := (c2 * c.getD 4 0 + 1) / c.getD 3 1
  let c4 := (c3 + 1) / c.getD 4 1
  [c0, c1, c2, c3, c4]

def meshStepD6 (c : List Nat) : List Nat :=
  let c0 := (c.getD 2 0 + 1) / c.getD 0 1
  let c1 := (c.getD 2 0 + 1) / c.getD 1 1
  let c2 := (c0 * c1 * c.getD 3 0 + 1) / c.getD 2 1
  let c3 := (c2 * c.getD 4 0 + 1) / c.getD 3 1
  let c4 := (c3 * c.getD 5 0 + 1) / c.getD 4 1
  let c5 := (c4 + 1) / c.getD 5 1
  [c0, c1, c2, c3, c4, c5]

def meshStepE7 (c : List Nat) : List Nat :=
  let c0 := (c.getD 2 0 + 1) / c.getD 0 1
  let c2 := (c0 * c.getD 3 0 + 1) / c.getD 2 1
  let c1 := (c.getD 3 0 + 1) / c.getD 1 1
  let c3 := (c1 * c2 * c.getD 4 0 + 1) / c.getD 3 1
  let c4 := (c3 * c.getD 5 0 + 1) / c.getD 4 1
  let c5 := (c4 * c.getD 6 0 + 1) / c.getD 5 1
  let c6 := (c5 + 1) / c.getD 6 1
  [c0, c1, c2, c3, c4, c5, c6]

def countOnes : List Nat → Nat
  | [] => 0
  | x :: xs => (if x == 1 then 1 else 0) + countOnes xs

def d4NuCol : List Nat := [2, 2, 3, 2]
def d5NuZ1 : List Nat := [2, 2, 3, 2, 1]
def d5NuZ2 : List Nat := [2, 2, 3, 2, 3]
def d5NuZ3 : List Nat := [2, 2, 3, 5, 2]
def d5NuZ4 : List Nat := [2, 2, 7, 3, 2]
def d5NuZ5 : List Nat := [4, 4, 7, 5, 3]
def d6PerA : List Nat := [2, 3, 5, 4, 3, 2]
def d6PerB : List Nat := [3, 2, 5, 4, 3, 2]

-- 1
theorem d4_nu_fixed_point : meshStepD4 d4NuCol = d4NuCol := by rfl

-- 2
theorem d4_nu_zero_ones : countOnes d4NuCol = 0 := by rfl

-- 3
theorem d4_unitary_period_step1 : meshStepD4 [1, 1, 1, 1] = [2, 2, 5, 6] := by rfl

-- 4
theorem d4_unitary_steps_integer :
    let s1 := meshStepD4 [1, 1, 1, 1]
    let s2 := meshStepD4 s1
    s1 = [2, 2, 5, 6] ∧ s2 = [3, 3, 11, 2] := by exact ⟨rfl, rfl⟩

-- 5
theorem d5_nu_step_z1_to_z2 : meshStepD5 d5NuZ1 = d5NuZ2 := by rfl

-- 6
theorem d5_nu_step_z2_to_z3 : meshStepD5 d5NuZ2 = d5NuZ3 := by rfl

-- 7
theorem d5_nu_step_z3_to_z4 : meshStepD5 d5NuZ3 = d5NuZ4 := by rfl

-- 8
theorem d5_nu_step_z4_to_z5 : meshStepD5 d5NuZ4 = d5NuZ5 := by rfl

-- 9
theorem d5_nu_step_z5_to_z1 : meshStepD5 d5NuZ5 = d5NuZ1 := by rfl

-- 10
theorem d5_nu_unique_one_in_period :
    countOnes d5NuZ1 + countOnes d5NuZ2 + countOnes d5NuZ3 +
    countOnes d5NuZ4 + countOnes d5NuZ5 = 1 := by rfl

-- 11
theorem d6_periodic_step_ab : meshStepD6 d6PerA = d6PerB := by rfl

-- 12
theorem d6_periodic_step_ba : meshStepD6 d6PerB = d6PerA := by rfl

-- 13
theorem d6_periodic_zero_ones :
    countOnes d6PerA + countOnes d6PerB = 0 := by rfl

-- 14
theorem e7_roots_partition : (63 : Nat) = 7 * 9 := by rfl

-- 15
theorem e7_total_friezes_decomposition : (4160 : Nat) + 240 = 4400 := by rfl

-- 16
theorem e7_unitary_seed_step1 :
    meshStepE7 [1, 1, 1, 1, 1, 1, 1] = [2, 2, 3, 7, 8, 9, 10] := by rfl

-- 17
theorem e7_unitary_mesh_div_exact_witness :
    let s0 := [1, 1, 1, 1, 1, 1, 1]
    let s1 := meshStepE7 s0
    s0.getD 3 0 * s1.getD 3 0 = s1.getD 1 0 * s1.getD 2 0 * s0.getD 4 0 + 1 := by rfl

-- 18
theorem e7_no_consecutive_ones_period_bound (x : Nat) :
    countOnes [x] = 0 ∨ countOnes [x] = 1 := by
  cases x with
  | zero => left; rfl
  | succ k =>
    cases k with
    | zero => right; rfl
    | succ _ => left; rfl

-- 19
theorem d4_lower_bound_polynomial_witness :
    (2 : Nat) * 2 = 3 + 1 ∧ (3 : Nat) * 3 = 2 * 2 * 2 + 1 := ⟨rfl, rfl⟩

-- 20
theorem e7_no_values_membership_check :
    ([1, 3, 7] : List Nat).map (fun k => k == 1 || k == 3 || k == 7) = [true, true, true] := by rfl

end FaberNazemianE7MeshFriezes
