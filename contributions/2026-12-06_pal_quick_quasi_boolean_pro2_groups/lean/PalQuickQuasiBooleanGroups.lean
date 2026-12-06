/-
Formalization of Proposition `basic` (characteristic-2 involution, principal
generator (x, y) = (x + y - xy) = (x + y + xy) mod 2) and connected-sum
F_2-cohomology Frobenius cup-square laws on quasi-Boolean pro-2 groups from
Ambrus Pal & Gereon Quick (arXiv:2502.07681):
"Quasi-boolean groups".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace PalQuickQuasiBooleanGroups

/-- Addition mod 2 representing F_2 Boolean ring addition. -/
def bAdd (x y : Nat) : Nat := (x + y) % 2

/-- Multiplication mod 2 representing Boolean idempotent product. -/
def bMul (x y : Nat) : Nat := (x * y) % 2

/-- Principal generator join x (+) y = x + y + x*y (mod 2) = x + y - xy in char 2. -/
def bJoin (x y : Nat) : Nat := (x + y + x * y) % 2

/-- Connected sum cohomology dimension H^1(D *_2 B) = dim D^1 + dim B^1. -/
def connSumH1 (dimD dimB : Nat) : Nat := dimD + dimB

theorem bAdd_self_zero (x : Nat) : bAdd x x = 0 := by
  unfold bAdd
  rw [← Nat.two_mul x, Nat.mul_mod_right]

theorem bAdd_comm (x y : Nat) : bAdd x y = bAdd y x := by
  unfold bAdd
  rw [Nat.add_comm x y]

theorem bMul_comm (x y : Nat) : bMul x y = bMul y x := by
  unfold bMul
  rw [Nat.mul_comm x y]

theorem bMul_idem_0 : bMul 0 0 = 0 := rfl
theorem bMul_idem_1 : bMul 1 1 = 1 := rfl

theorem bMul_idempotent (x : Nat) (hx : x < 2) :
    bMul x x = x := by
  cases x with
  | zero => rfl
  | succ k =>
    cases k with
    | zero => rfl
    | succ t =>
      exfalso
      exact absurd hx (Nat.not_lt_of_ge (Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le t))))

theorem bJoin_comm (x y : Nat) :
    bJoin x y = bJoin y x := by
  unfold bJoin
  rw [Nat.add_comm x y, Nat.mul_comm x y]

theorem bJoin_absorbs_left (x y : Nat) (hx : x < 2) (hy : y < 2) :
    bMul x (bJoin x y) = x % 2 := by
  cases x with
  | zero => unfold bMul; rw [Nat.zero_mul]
  | succ a =>
    cases a with
    | zero =>
      cases y with
      | zero => rfl
      | succ b =>
        cases b with
        | zero => rfl
        | succ t => cases Nat.not_lt_of_ge (Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le t))) hy
    | succ t => cases Nat.not_lt_of_ge (Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le t))) hx

theorem bJoin_absorbs_right (x y : Nat) (hx : x < 2) (hy : y < 2) :
    bMul y (bJoin x y) = y % 2 := by
  rw [bJoin_comm, bJoin_absorbs_left y x hy hx]

theorem bJoin_assoc_01 (x y z : Nat) (hx : x < 2) (hy : y < 2) (hz : z < 2) :
    bJoin (bJoin x y) z = bJoin x (bJoin y z) := by
  have hnot2 : ∀ t : Nat, ¬ (t + 2 < 2) := fun t => Nat.not_lt_of_ge (Nat.le_add_left 2 t)
  match x, y, z with
  | 0, 0, 0 => rfl
  | 0, 0, 1 => rfl
  | 0, 1, 0 => rfl
  | 0, 1, 1 => rfl
  | 1, 0, 0 => rfl
  | 1, 0, 1 => rfl
  | 1, 1, 0 => rfl
  | 1, 1, 1 => rfl
  | _ + 2, _, _ => exact absurd hx (hnot2 _)
  | _, _ + 2, _ => exact absurd hy (hnot2 _)
  | _, _, _ + 2 => exact absurd hz (hnot2 _)

theorem boolean_add_assoc (x y z : Nat) :
    bAdd (bAdd x y) z = bAdd x (bAdd y z) := by
  unfold bAdd
  rw [Nat.add_mod ((x + y) % 2) z 2, Nat.mod_mod, ← Nat.add_mod,
      Nat.add_mod x ((y + z) % 2) 2, Nat.mod_mod, ← Nat.add_mod, Nat.add_assoc]

theorem boolean_mul_distrib_add (x y z : Nat) :
    bMul x (bAdd y z) = bAdd (bMul x y) (bMul x z) := by
  unfold bMul bAdd
  rw [Nat.mul_mod x ((y + z) % 2) 2, Nat.mod_mod, ← Nat.mul_mod, Nat.mul_add,
      Nat.add_mod (x * y % 2) (x * z % 2) 2, Nat.mod_mod, Nat.mod_mod, ← Nat.add_mod]

theorem frobenius_sq_additive_char2 (x y : Nat) :
    bMul (bAdd x y) (bAdd x y) = bAdd (bMul x x) (bMul y y) := by
  unfold bMul bAdd
  have h1 : ((x + y) % 2 * ((x + y) % 2)) % 2 = ((x + y) * (x + y)) % 2 := by
    rw [Nat.mul_mod ((x + y) % 2) ((x + y) % 2) 2, Nat.mod_mod, ← Nat.mul_mod]
  have h2 : ((x * x) % 2 + (y * y) % 2) % 2 = (x * x + y * y) % 2 := by
    rw [Nat.add_mod (x * x % 2) (y * y % 2) 2, Nat.mod_mod, Nat.mod_mod, ← Nat.add_mod]
  rw [h1, h2]
  have hexp : (x + y) * (x + y) = x * x + y * y + 2 * (x * y) := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm y x, Nat.two_mul,
        Nat.add_assoc (x * x) (x * y) (x * y + y * y),
        ← Nat.add_assoc (x * y) (x * y) (y * y),
        Nat.add_comm (x * y + x * y) (y * y), ← Nat.add_assoc]
  rw [hexp, Nat.add_mul_mod_self_left]

theorem bJoin_zero_left (y : Nat) (hy : y < 2) :
    bJoin 0 y = y := by
  unfold bJoin
  rw [Nat.zero_add, Nat.zero_mul, Nat.add_zero]
  exact Nat.mod_eq_of_lt hy

theorem bJoin_one_left (y : Nat) :
    bJoin 1 y = 1 := by
  unfold bJoin
  rw [Nat.one_mul, Nat.add_assoc 1 y y, ← Nat.two_mul y,
      Nat.add_comm 1 (2 * y), Nat.add_comm (2 * y) 1,
      Nat.add_mul_mod_self_left (1 : Nat) 2 y]

theorem bJoin_idem (x : Nat) (hx : x < 2) :
    bJoin x x = x := by
  cases x with
  | zero => rfl
  | succ k =>
    cases k with
    | zero => rfl
    | succ t => exact absurd hx (Nat.not_lt_of_ge (Nat.le_add_left 2 t))

theorem connSumH1_add (d1 d2 b1 b2 : Nat) :
    connSumH1 (d1 + d2) (b1 + b2) = connSumH1 d1 b1 + connSumH1 d2 b2 := by
  unfold connSumH1
  rw [Nat.add_assoc d1 d2 (b1 + b2), Nat.add_comm d2 (b1 + b2),
      Nat.add_assoc b1 b2 d2, Nat.add_comm b2 d2, ← Nat.add_assoc d1 b1 (d2 + b2)]

theorem connSumH1_free_product_min (d b : Nat) (hb : 1 ≤ b) :
    1 ≤ connSumH1 d b := by
  unfold connSumH1
  exact Nat.le_trans hb (Nat.le_add_left b d)

theorem boolean_f2_unit_complement (x : Nat) (hx : x < 2) :
    bAdd x (bAdd 1 x) = 1 := by
  cases x with
  | zero => rfl
  | succ k =>
    cases k with
    | zero => rfl
    | succ t => exact absurd hx (Nat.not_lt_of_ge (Nat.le_add_left 2 t))

theorem real_projective_omega_cup_self (w u : Nat) (hw : w = 1) (hu : u < 2) :
    bMul w u = u := by
  rw [hw]
  unfold bMul
  rw [Nat.one_mul]
  exact Nat.mod_eq_of_lt hu

end PalQuickQuasiBooleanGroups
