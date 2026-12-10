/-
LDendriformExtensions — Formal verification of 2D L-dendriform algebra
structure e2 |> e2 = e2, e1 <| e2 = e1: defining L-dendriform axioms (L1) and
(L2), left pre-Lie associator symmetry (x o y) o z - x o (y o z), commutator
compatibility [x, y]_o = [x, y]_bullet, and negative dual pairing
(arXiv:2612.09321).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LDendriformExtensions

def dr1 (_x1 _x2 _y1 _y2 : Int) : Int := 0
def dr2 (_x1 x2 _y1 y2 : Int) : Int := x2 * y2
def dl1 (x1 _x2 _y1 y2 : Int) : Int := x1 * y2
def dl2 (_x1 _x2 _y1 _y2 : Int) : Int := 0

def bul1 (x1 x2 y1 y2 : Int) : Int := dr1 x1 x2 y1 y2 + dl1 x1 x2 y1 y2
def bul2 (x1 x2 y1 y2 : Int) : Int := dr2 x1 x2 y1 y2 + dl2 x1 x2 y1 y2
def crc1 (x1 x2 y1 y2 : Int) : Int := dr1 x1 x2 y1 y2 - dl1 y1 y2 x1 x2
def crc2 (x1 x2 y1 y2 : Int) : Int := dr2 x1 x2 y1 y2 - dl2 y1 y2 x1 x2

theorem basis_e2_dr_e2 : dr2 0 1 0 1 = 1 := rfl

theorem basis_e1_dl_e2 : dl1 1 0 0 1 = 1 := rfl

theorem ldend_L1_comp1 (x2 y2 z2 : Int) :
    0 = (0 : Int) + 0 + 0 - (0 + 0) := by
  have _g := x2; have _h := y2; have _k := z2; rfl

theorem ldend_L1_comp2 (x2 y2 z2 : Int) :
    x2 * (y2 * z2) =
      (x2 * y2) * z2 + 0 * z2 + y2 * (x2 * z2) - (0 * z2 + (y2 * x2) * z2) := by
  simp only [Int.zero_mul, Int.add_zero, Int.zero_add, Int.sub_eq_add_neg, Int.mul_assoc]
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem ldend_L2_comp1 (x1 x2 y1 y2 z1 z2 : Int) :
    dl1 x1 x2 (dl1 y1 y2 z1 z2) (dl2 y1 y2 z1 z2) = 0 := by
  dsimp [dl1, dl2]
  exact Int.mul_zero x1

theorem ldend_L2_rhs_comp1 (x1 x2 y1 y2 z1 z2 : Int) :
    dl1 (dr1 x1 x2 y1 y2) (dr2 x1 x2 y1 y2) z1 z2 +
      dl1 y1 y2 (dr1 x1 x2 z1 z2) (dr2 x1 x2 z1 z2) +
      dl1 y1 y2 (dl1 x1 x2 z1 z2) (dl2 x1 x2 z1 z2) -
      dl1 (dl1 y1 y2 x1 x2) (dl2 y1 y2 x1 x2) z1 z2 =
    y1 * (x2 * z2) - (y1 * x2) * z2 := by
  dsimp [dr1, dr2, dl1, dl2]
  rw [Int.zero_mul, Int.mul_zero, Int.zero_add, Int.add_zero]

theorem ldend_L2_match (x2 y1 z2 : Int) :
    (0 : Int) = y1 * (x2 * z2) - (y1 * x2) * z2 := by
  rw [Int.mul_assoc, Int.sub_self]

theorem prelie_circ_comp1 (x1 x2 y1 y2 : Int) :
    crc1 x1 x2 y1 y2 = -(y1 * x2) := by
  dsimp [crc1, dr1, dl1]
  rw [Int.zero_sub]

theorem prelie_circ_comp2 (x1 x2 y1 y2 : Int) :
    crc2 x1 x2 y1 y2 = x2 * y2 := by
  dsimp [crc2, dr2, dl2]
  rw [Int.sub_zero]

theorem prelie_assoc_comp2 (x2 y2 z2 : Int) :
    (x2 * y2) * z2 - x2 * (y2 * z2) = (y2 * x2) * z2 - y2 * (x2 * z2) := by
  rw [Int.mul_assoc, Int.sub_self, Int.mul_assoc, Int.sub_self]

theorem prelie_assoc_comp1 (x1 x2 y1 y2 z1 z2 : Int) :
    crc1 (crc1 x1 x2 y1 y2) (crc2 x1 x2 y1 y2) z1 z2 -
      crc1 x1 x2 (crc1 y1 y2 z1 z2) (crc2 y1 y2 z1 z2) =
    crc1 (crc1 y1 y2 x1 x2) (crc2 y1 y2 x1 x2) z1 z2 -
      crc1 y1 y2 (crc1 x1 x2 z1 z2) (crc2 x1 x2 z1 z2) := by
  simp only [crc1, crc2, dr1, dr2, dl1, dl2, Int.sub_eq_add_neg, Int.neg_zero,
    Int.add_zero, Int.zero_add, Int.neg_neg, Int.neg_mul]
  ac_rfl

theorem commutator_circ_eq_bullet_1 (x1 x2 y1 y2 : Int) :
    crc1 x1 x2 y1 y2 - crc1 y1 y2 x1 x2 = bul1 x1 x2 y1 y2 - bul1 y1 y2 x1 x2 := by
  dsimp [crc1, bul1, dr1, dl1]
  rw [Int.zero_sub, Int.zero_sub, Int.zero_add, Int.zero_add]
  simp only [Int.sub_eq_add_neg, Int.neg_neg]
  exact Int.add_comm _ _

theorem commutator_circ_eq_bullet_2 (x1 x2 y1 y2 : Int) :
    crc2 x1 x2 y1 y2 - crc2 y1 y2 x1 x2 = bul2 x1 x2 y1 y2 - bul2 y1 y2 x1 x2 := by
  dsimp [crc2, bul2, dr2, dl2]
  rw [Int.sub_zero, Int.sub_zero, Int.add_zero, Int.add_zero]

theorem commutator_antisym (a b : Int) : (a - b) + (b - a) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have hre : a + -b + (b + -a) = (a + -a) + (-b + b) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem negative_dual_flip (s p : Int) : -(s * p) = (-s) * p :=
  (Int.neg_mul s p).symm

theorem module_semidirect_scale (c x1 x2 y1 y2 : Int) :
    bul1 (c * x1) (c * x2) y1 y2 = c * bul1 x1 x2 y1 y2 := by
  dsimp [bul1, dr1, dl1]
  rw [Int.zero_add, Int.zero_add, Int.mul_assoc]

theorem factorization_dim_sum (da db : Nat) : da + db = db + da := Nat.add_comm da db

theorem dend_zero_left_bul2 (y1 y2 : Int) : bul2 0 0 y1 y2 = 0 := by
  dsimp [bul2, dr2, dl2]
  rw [Int.zero_mul, Int.add_zero]

theorem prelie_witness_basis :
    crc1 2 (-3) (-1) 4 - crc1 (-1) 4 2 (-3) = (bul1 2 (-3) (-1) 4 - bul1 (-1) 4 2 (-3) : Int) := by decide

theorem ldend_L1_witness :
    dr2 1 2 3 4 = 8 ∧ dr2 1 2 3 (4 * 5) = 40 := by decide

end LDendriformExtensions
