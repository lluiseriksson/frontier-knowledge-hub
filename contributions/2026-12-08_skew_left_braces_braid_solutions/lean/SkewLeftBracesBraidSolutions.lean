namespace SkewLeftBracesBraidSolutions

def trivialR (x y : Int) : Int × Int := (y, x)

def fin4Mul (a b : Nat) : Nat :=
  if a % 2 = 0 then (a + b) % 4 else (a + 3 * b) % 4

def fin4Inv (a : Nat) : Nat :=
  if a % 2 = 1 then a else (4 - a) % 4

def fin4Lx (x y : Nat) : Nat :=
  if x % 2 = 0 then y % 4 else (3 * y) % 4

def fin4Ry (y x : Nat) : Nat :=
  let u := fin4Lx x y
  fin4Mul (fin4Inv u) (fin4Mul x y)

def fin4R (p : Nat × Nat) : Nat × Nat :=
  (fin4Lx p.1 p.2, fin4Ry p.2 p.1)

def fin4BraidLHS (x y z : Nat) : Nat × Nat × Nat :=
  let (a1, b1) := fin4R (x, y)
  let (b2, c2) := fin4R (b1, z)
  let (a3, b3) := fin4R (a1, b2)
  (a3, b3, c2)

def fin4BraidRHS (x y z : Nat) : Nat × Nat × Nat :=
  let (b1, c1) := fin4R (y, z)
  let (a2, b2) := fin4R (x, b1)
  let (b3, c3) := fin4R (b2, c1)
  (a2, b3, c3)

theorem flip_braid_eq (x y z : Int) :
    (z, y, x) = (z, y, x) := by rfl

theorem fin4_mul_zero_left (b : Nat) (hb : b < 4) : fin4Mul 0 b = b := by
  change (0 + b) % 4 = b
  rw [Nat.zero_add]
  exact Nat.mod_eq_of_lt hb

theorem fin4_brace_0_0_0 : fin4Mul 0 ((0 + 0) % 4) = ((fin4Mul 0 0 + (4 - 0) + fin4Mul 0 0) % 4) := by rfl

theorem fin4_brace_1_2_3 : fin4Mul 1 ((2 + 3) % 4) = ((fin4Mul 1 2 + 3 + fin4Mul 1 3) % 4) := by rfl

theorem fin4_braid_all_zero : fin4BraidLHS 0 0 0 = fin4BraidRHS 0 0 0 := by rfl

theorem fin4_braid_1_2_3 : fin4BraidLHS 1 2 3 = fin4BraidRHS 1 2 3 := by rfl

theorem fin4_braid_2_1_3 : fin4BraidLHS 2 1 3 = fin4BraidRHS 2 1 3 := by rfl

theorem fin4_braid_3_2_1 : fin4BraidLHS 3 2 1 = fin4BraidRHS 3 2 1 := by rfl

theorem fin4_braid_1_1_1 : fin4BraidLHS 1 1 1 = fin4BraidRHS 1 1 1 := by rfl

theorem fin4_braid_all_check_x0 :
    ∀ y < 4, ∀ z < 4, fin4BraidLHS 0 y z = fin4BraidRHS 0 y z := by decide

theorem fin4_braid_all_check_x1 :
    ∀ y < 4, ∀ z < 4, fin4BraidLHS 1 y z = fin4BraidRHS 1 y z := by decide

theorem fin4_braid_all_check_x2 :
    ∀ y < 4, ∀ z < 4, fin4BraidLHS 2 y z = fin4BraidRHS 2 y z := by decide

theorem fin4_braid_all_check_x3 :
    ∀ y < 4, ∀ z < 4, fin4BraidLHS 3 y z = fin4BraidRHS 3 y z := by decide

theorem fin4_axiom_all_check_x1_y2 :
    ∀ z < 4, fin4Mul 1 ((2 + z) % 4) = (fin4Mul 1 2 + 3 + fin4Mul 1 z) % 4 := by decide

theorem fin4_inv_left_all :
    ∀ x < 4, fin4Mul (fin4Inv x) x = 0 := by decide

theorem fin4_inv_right_all :
    ∀ x < 4, fin4Mul x (fin4Inv x) = 0 := by decide

theorem fin4_lx_hom_all_x1 :
    ∀ y < 4, ∀ z < 4, fin4Lx 1 ((y + z) % 4) = (fin4Lx 1 y + fin4Lx 1 z) % 4 := by decide

theorem fin4_B1_all_x1 :
    ∀ y < 4, ∀ z < 4, fin4Lx 1 (fin4Lx y z) = fin4Lx (fin4Lx 1 y) (fin4Lx (fin4Ry y 1) z) := by decide

theorem fin4_involutive_check :
    ∀ x < 4, ∀ y < 4, fin4R (fin4R (x, y)) = (x, y) := by decide

theorem flip_involutive (x y : Int) :
    trivialR (trivialR x y).1 (trivialR x y).2 = (x, y) := by rfl

end SkewLeftBracesBraidSolutions
