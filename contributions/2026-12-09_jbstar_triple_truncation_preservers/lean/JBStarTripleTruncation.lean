-- JBStarTripleTruncation.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09899

namespace JBStarTripleTruncation

def jTriple2 (x y z : Int) : Int := x * y * z + z * y * x

def quadOp (x z : Int) : Int := x * z * x

def qBilin2 (a b z : Int) : Int := a * z * b + b * z * a

def truncGap (a b : Int) : Int := a * a - a * b

def dDiffSq (a b c : Int) : Int := (a * c - b * c) * (a * c - b * c)

theorem jTriple2_symm (x y z : Int) :
    jTriple2 z y x = jTriple2 x y z := by
  dsimp [jTriple2]
  rw [Int.add_comm]

theorem jTriple2_diag (x : Int) :
    jTriple2 x x x = 2 * (x * x * x) := by
  dsimp [jTriple2]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem jTriple2_scale_first (k x y z : Int) :
    jTriple2 (k * x) y z = k * jTriple2 x y z := by
  dsimp [jTriple2]
  have h1 : k * x * y * z = k * (x * y * z) := by ac_rfl
  have h2 : z * y * (k * x) = k * (z * y * x) := by ac_rfl
  rw [h1, h2, Int.mul_add]

theorem jTriple2_scale_mid (k x y z : Int) :
    jTriple2 x (k * y) z = k * jTriple2 x y z := by
  dsimp [jTriple2]
  have h1 : x * (k * y) * z = k * (x * y * z) := by ac_rfl
  have h2 : z * (k * y) * x = k * (z * y * x) := by ac_rfl
  rw [h1, h2, Int.mul_add]

theorem jTriple2_scale_all (k x y z : Int) :
    jTriple2 (k * x) (k * y) (k * z) = (k * k * k) * jTriple2 x y z := by
  dsimp [jTriple2]
  have h1 : k * x * (k * y) * (k * z) = (k * k * k) * (x * y * z) := by ac_rfl
  have h2 : k * z * (k * y) * (k * x) = (k * k * k) * (z * y * x) := by ac_rfl
  rw [h1, h2, Int.mul_add]

theorem jTriple2_zero_mid (x z : Int) :
    jTriple2 x 0 z = 0 := by
  dsimp [jTriple2]
  rw [Int.mul_zero, Int.zero_mul, Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem jTriple2_add_first (x1 x2 y z : Int) :
    jTriple2 (x1 + x2) y z = jTriple2 x1 y z + jTriple2 x2 y z := by
  dsimp [jTriple2]
  simp only [Int.add_mul, Int.mul_add]
  ac_rfl

theorem jTriple2_add_mid (x y1 y2 z : Int) :
    jTriple2 x (y1 + y2) z = jTriple2 x y1 z + jTriple2 x y2 z := by
  dsimp [jTriple2]
  simp only [Int.add_mul, Int.mul_add]
  ac_rfl

theorem quadOp_scale (k x z : Int) :
    quadOp (k * x) z = (k * k) * quadOp x z := by
  dsimp [quadOp]
  ac_rfl

theorem quadOp_zero_mid (x : Int) :
    quadOp x 0 = 0 := by
  dsimp [quadOp]
  rw [Int.mul_zero, Int.zero_mul]

theorem quadOp_idempotent (e : Int) (he : e * e = e) :
    quadOp e e = e := by
  dsimp [quadOp]
  rw [he, he]

theorem qBilin2_diag (x z : Int) :
    qBilin2 x x z = 2 * quadOp x z := by
  dsimp [qBilin2, quadOp]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem qBilin2_symm (a b z : Int) :
    qBilin2 b a z = qBilin2 a b z := by
  dsimp [qBilin2]
  rw [Int.add_comm]

theorem cube_L_Q_identity (x y z : Int) :
    3 * jTriple2 x y (quadOp x z) =
      2 * qBilin2 (quadOp x y) x z + qBilin2 x (quadOp x y) z := by
  dsimp [jTriple2, quadOp, qBilin2]
  have e1 : x * y * (x * z * x) = x * x * x * y * z := by ac_rfl
  have e2 : x * z * x * y * x = x * x * x * y * z := by ac_rfl
  have e3 : x * y * x * z * x = x * x * x * y * z := by ac_rfl
  have e4 : x * z * (x * y * x) = x * x * x * y * z := by ac_rfl
  rw [e1, e2, e3, e4]
  have h2 : ∀ w : Int, w + w = 2 * w := fun w => by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2 (x * x * x * y * z)]
  have c3 : (3 : Int) = 2 + 1 := rfl
  rw [c3, Int.add_mul, Int.one_mul]

theorem jordan_triple_derivation_scalar (a b x y z : Int) :
    jTriple2 a b (jTriple2 x y z) - jTriple2 x y (jTriple2 a b z) =
      jTriple2 (jTriple2 a b x) y z - jTriple2 x (jTriple2 b a y) z := by
  dsimp [jTriple2]
  have k1 : a * b * (x * y * z + z * y * x) + (x * y * z + z * y * x) * b * a = 4 * (a * b * x * y * z) := by
    have e1 : a * b * (x * y * z) = a * b * x * y * z := by ac_rfl
    have e2 : a * b * (z * y * x) = a * b * x * y * z := by ac_rfl
    have e3 : x * y * z * b * a = a * b * x * y * z := by ac_rfl
    have e4 : z * y * x * b * a = a * b * x * y * z := by ac_rfl
    rw [Int.mul_add, Int.add_mul, Int.add_mul, e1, e2, e3, e4]
    have c4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [c4, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]
    ac_rfl
  have k2 : x * y * (a * b * z + z * b * a) + (a * b * z + z * b * a) * y * x = 4 * (a * b * x * y * z) := by
    have e1 : x * y * (a * b * z) = a * b * x * y * z := by ac_rfl
    have e2 : x * y * (z * b * a) = a * b * x * y * z := by ac_rfl
    have e3 : a * b * z * y * x = a * b * x * y * z := by ac_rfl
    have e4 : z * b * a * y * x = a * b * x * y * z := by ac_rfl
    rw [Int.mul_add, Int.add_mul, Int.add_mul, e1, e2, e3, e4]
    have c4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [c4, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]
    ac_rfl
  have k3 : (a * b * x + x * b * a) * y * z + z * y * (a * b * x + x * b * a) = 4 * (a * b * x * y * z) := by
    have e2 : x * b * a * y * z = a * b * x * y * z := by ac_rfl
    have e3 : z * y * (a * b * x) = a * b * x * y * z := by ac_rfl
    have e4 : z * y * (x * b * a) = a * b * x * y * z := by ac_rfl
    rw [Int.add_mul, Int.add_mul, Int.mul_add, e2, e3, e4]
    have c4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [c4, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]
    ac_rfl
  have k4 : x * (b * a * y + y * a * b) * z + z * (b * a * y + y * a * b) * x = 4 * (a * b * x * y * z) := by
    have e1 : x * (b * a * y) * z = a * b * x * y * z := by ac_rfl
    have e2 : x * (y * a * b) * z = a * b * x * y * z := by ac_rfl
    have e3 : z * (b * a * y) * x = a * b * x * y * z := by ac_rfl
    have e4 : z * (y * a * b) * x = a * b * x * y * z := by ac_rfl
    rw [Int.mul_add, Int.add_mul, Int.mul_add, Int.add_mul, e1, e2, e3, e4]
    have c4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [c4, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]
    ac_rfl
  rw [k1, k2, k3, k4]

theorem truncGap_refl (a : Int) : truncGap a a = 0 := by
  dsimp [truncGap]
  rw [Int.sub_self]

theorem truncGap_symm_eq (a b : Int) (h1 : a * b = a) (h2 : b * a = b) (hc : a * b = b * a) :
    a = b := by
  rw [← h1, hc, h2]

theorem dDiffSq_factor (a b c : Int) :
    dDiffSq a b c = (a - b) * (a - b) * (c * c) := by
  dsimp [dDiffSq]
  rw [← Int.sub_mul]
  ac_rfl

theorem dDiffSq_nonneg (a b c : Int) : 0 <= dDiffSq a b c := by
  dsimp [dDiffSq]
  if h : 0 <= a * c - b * c then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - (a * c - b * c) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (a * c - b * c) (a * c - b * c)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem dDiffSq_zero_of_eq (a c : Int) : dDiffSq a a c = 0 := by
  dsimp [dDiffSq]
  rw [Int.sub_self, Int.mul_zero]

end JBStarTripleTruncation
