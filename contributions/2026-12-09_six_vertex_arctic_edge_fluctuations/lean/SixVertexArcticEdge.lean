-- SixVertexArcticEdge.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09921

namespace SixVertexArcticEdge

def deltaNum (a b c : Int) : Int := a * a + b * b - c * c

def deltaDen (a b : Int) : Int := 2 * a * b

def freeFermionGap (a b c : Int) : Int := c * c - (a * a + b * b)

def involutionCleared (b c u1 w1 : Int) : Int := b * b * u1 * w1 - c * c

def partitionZ2 (a b c : Int) : Int := a * a * (b * b) + c * c * (a * a + b * b)

def envelopePhi (f x y u l : Int) : Int := f - x * u - y * l

theorem deltaNum_free_fermion_pythagorean (a b c : Int) (h : c * c = a * a + b * b) :
    deltaNum a b c = 0 := by
  dsimp [deltaNum]
  rw [h, Int.sub_self]

theorem deltaNum_eq_neg_freeFermionGap (a b c : Int) :
    deltaNum a b c = -freeFermionGap a b c := by
  dsimp [deltaNum, freeFermionGap]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem delta_upper_square_identity (a b c : Int) :
    deltaNum a b c + deltaDen a b = (a + b) * (a + b) - c * c := by
  dsimp [deltaNum, deltaDen]
  have hs : (a + b) * (a + b) = a * a + b * b + 2 * a * b := by
    simp only [Int.add_mul, Int.mul_add]
    have h2 : 2 * a * b = a * b + b * a := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm b a]
    rw [h2]
    ac_rfl
  rw [hs, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem delta_lower_square_identity (a b c : Int) :
    deltaDen a b - deltaNum a b c = c * c - (a - b) * (a - b) := by
  dsimp [deltaNum, deltaDen]
  have hs : (a - b) * (a - b) = a * a + b * b + -(2 * a * b) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * a * b = a * b + b * a := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm b a]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [hs]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem deltaNum_at_c_zero (a b : Int) :
    deltaNum a b 0 = a * a + b * b := by
  dsimp [deltaNum]
  rw [Int.sub_zero]

theorem deltaNum_symm_ab (a b c : Int) :
    deltaNum b a c = deltaNum a b c := by
  dsimp [deltaNum]
  rw [Int.add_comm (b * b) (a * a)]

theorem deltaDen_symm_ab (a b : Int) :
    deltaDen b a = deltaDen a b := by
  dsimp [deltaDen]
  ac_rfl

theorem deltaNum_scale (k a b c : Int) :
    deltaNum (k * a) (k * b) (k * c) = (k * k) * deltaNum a b c := by
  dsimp [deltaNum]
  have hm : ∀ x : Int, (k * x) * (k * x) = (k * k) * (x * x) := fun x => by ac_rfl
  rw [hm a, hm b, hm c, Int.mul_sub, Int.mul_add]

theorem deltaDen_scale (k a b : Int) :
    deltaDen (k * a) (k * b) = (k * k) * deltaDen a b := by
  dsimp [deltaDen]
  ac_rfl

theorem involutionCleared_symm_uw (b c u1 w1 : Int) :
    involutionCleared b c w1 u1 = involutionCleared b c u1 w1 := by
  dsimp [involutionCleared]
  have hm : b * b * w1 * u1 = b * b * u1 * w1 := by ac_rfl
  rw [hm]

theorem involutionCleared_zero_iff (b c u1 w1 : Int) (h : b * b * u1 * w1 = c * c) :
    involutionCleared b c u1 w1 = 0 := by
  dsimp [involutionCleared]
  rw [h, Int.sub_self]

theorem involutionCleared_unit_diag (c : Int) :
    involutionCleared 1 c c c = 0 := by
  dsimp [involutionCleared]
  simp only [Int.one_mul, Int.sub_self]

theorem involutionCleared_scale (k b c u1 w1 : Int) :
    involutionCleared (k * b) (k * c) u1 w1 = (k * k) * involutionCleared b c u1 w1 := by
  dsimp [involutionCleared]
  have h1 : (k * b) * (k * b) * u1 * w1 = (k * k) * (b * b * u1 * w1) := by ac_rfl
  have h2 : (k * c) * (k * c) = (k * k) * (c * c) := by ac_rfl
  rw [h1, h2, Int.mul_sub]

theorem partitionZ2_symm_ab (a b c : Int) :
    partitionZ2 b a c = partitionZ2 a b c := by
  dsimp [partitionZ2]
  rw [Int.mul_comm (b * b) (a * a), Int.add_comm (b * b) (a * a)]

theorem partitionZ2_nonneg (a b c : Int) :
    0 <= partitionZ2 a b c := by
  dsimp [partitionZ2]
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.mul_nonneg (sq_nn a) (sq_nn b))
    (Int.mul_nonneg (sq_nn c) (Int.add_nonneg (sq_nn a) (sq_nn b)))

theorem partitionZ2_at_c_zero (a b : Int) :
    partitionZ2 a b 0 = (a * b) * (a * b) := by
  dsimp [partitionZ2]
  rw [Int.zero_mul, Int.add_zero]
  ac_rfl

theorem partitionZ2_monotone_c (a b c1 c2 : Int) (hc1 : 0 <= c1) (h12 : c1 <= c2) :
    partitionZ2 a b c1 <= partitionZ2 a b c2 := by
  dsimp [partitionZ2]
  have hc2 : 0 <= c2 := Int.le_trans hc1 h12
  have hcsq : c1 * c1 <= c2 * c2 := Int.mul_le_mul h12 h12 hc1 hc2
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hcsq (Int.add_nonneg (sq_nn a) (sq_nn b))) (a * a * (b * b))

theorem envelopePhi_antitone_x (f x1 x2 y u l : Int) (hu : 0 <= u) (hx : x1 <= x2) :
    envelopePhi f x2 y u l <= envelopePhi f x1 y u l := by
  dsimp [envelopePhi]
  have hm : x1 * u <= x2 * u := Int.mul_le_mul_of_nonneg_right hx hu
  have hneg : -(x2 * u) <= -(x1 * u) := Int.neg_le_neg hm
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_left hneg f) (-(y * l))

theorem envelopePhi_antitone_y (f x y1 y2 u l : Int) (hl : 0 <= l) (hy : y1 <= y2) :
    envelopePhi f x y2 u l <= envelopePhi f x y1 u l := by
  dsimp [envelopePhi]
  have hm : y1 * l <= y2 * l := Int.mul_le_mul_of_nonneg_right hy hl
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg hm) (f - x * u)

theorem envelopePhi_monotone_f (f1 f2 x y u l : Int) (hf : f1 <= f2) :
    envelopePhi f1 x y u l <= envelopePhi f2 x y u l := by
  dsimp [envelopePhi]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right hf (-(x * u))) (-(y * l))

end SixVertexArcticEdge
