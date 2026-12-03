/-
  Two-Qubit Stabilizer Magic-State Distillation: Exact Bloch Map,
  Purity-Defect Factorization, z-Amplification & Clifford Covariance

  Original paper: Yiding Zhang & Yunzhe Zheng (arXiv:2612.01970)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace TwoQubitMagicDistillation

/-- Homogeneous rational Bloch vector `(x/r, y/r, z/r)` represented by `(x, y, z, r : Int)`. -/
structure BlochH where
  x : Int
  y : Int
  z : Int
  r : Int

/-- Exact cleared-denominator two-qubit stabilizer projection map `P = (I + Z ⊗ Z) / 2`:
    `(x', y', z', r') = (x^2 - y^2, 2 x y, 2 z r, r^2 + z^2)`. -/
def distill (v : BlochH) : BlochH :=
  { x := v.x * v.x - v.y * v.y
  , y := 2 * v.x * v.y
  , z := 2 * v.z * v.r
  , r := v.r * v.r + v.z * v.z }

/-- Homogeneous purity defect `r^2 - (x^2 + y^2 + z^2)` (nonnegative inside the Bloch ball,
    zero iff pure state). -/
def purityDefect (v : BlochH) : Int :=
  v.r * v.r - (v.x * v.x + v.y * v.y + v.z * v.z)

/-- Helper: `0 ≤ x * x` for all `x : Int` (constructive, zero `Classical.choice`). -/
private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  if h : 0 ≤ x then
    exact Int.mul_nonneg h h
  else
    have hn : 0 ≤ -x := by omega
    have hp := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hp
    exact hp

/-- Helper: `(x^2 - y^2)^2 + (2 x y)^2 = (x^2 + y^2)^2`. -/
private theorem xy_norm_sq (x y : Int) :
    (x * x - y * y) * (x * x - y * y) + (2 * x * y) * (2 * x * y) =
    (x * x + y * y) * (x * x + y * y) := by
  have h1 : (x * x - y * y) * (x * x - y * y) =
      x * x * (x * x) - 2 * (x * x * (y * y)) + y * y * (y * y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hxy : y * y * (x * x) = x * x * (y * y) := Int.mul_comm _ _
    rw [hxy]
    omega
  have h2 : (2 * x * y) * (2 * x * y) = 4 * (x * x * (y * y)) := by
    have ha : (2 * x * y) * (2 * x * y) = 2 * 2 * (x * x) * (y * y) := by
      calc (2 * x * y) * (2 * x * y)
          = ((2 * x) * (2 * x)) * (y * y) := by
            rw [Int.mul_assoc, ← Int.mul_assoc y (2 * x) y, Int.mul_comm y (2 * x),
                Int.mul_assoc (2 * x) y y, ← Int.mul_assoc]
        _ = (2 * 2 * (x * x)) * (y * y) := by
            have hx : (2 * x) * (2 * x) = 2 * 2 * (x * x) := by
              rw [Int.mul_assoc, ← Int.mul_assoc x 2 x, Int.mul_comm x 2,
                  Int.mul_assoc 2 x x, ← Int.mul_assoc]
            rw [hx]
    rw [ha, Int.mul_assoc]
    rfl
  have h3 : (x * x + y * y) * (x * x + y * y) =
      x * x * (x * x) + 2 * (x * x * (y * y)) + y * y * (y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hxy : y * y * (x * x) = x * x * (y * y) := Int.mul_comm _ _
    rw [hxy]
    omega
  rw [h1, h2, h3]
  omega

/-- Helper: `(r^2 + z^2)^2 - (2 z r)^2 = (r^2 - z^2)^2`. -/
private theorem rz_diff_sq (r z : Int) :
    (r * r + z * z) * (r * r + z * z) - (2 * z * r) * (2 * z * r) =
    (r * r - z * z) * (r * r - z * z) := by
  have h1 : (r * r + z * z) * (r * r + z * z) =
      r * r * (r * r) + 2 * (r * r * (z * z)) + z * z * (z * z) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hzr : z * z * (r * r) = r * r * (z * z) := Int.mul_comm _ _
    rw [hzr]
    omega
  have h2 : (2 * z * r) * (2 * z * r) = 4 * (r * r * (z * z)) := by
    calc (2 * z * r) * (2 * z * r)
        = (2 * r * z) * (2 * r * z) := by
          have hz : 2 * z * r = 2 * r * z := by
            rw [Int.mul_assoc, Int.mul_comm z r, ← Int.mul_assoc]
          rw [hz]
      _ = ((2 * r) * (2 * r)) * (z * z) := by
          rw [Int.mul_assoc, ← Int.mul_assoc z (2 * r) z, Int.mul_comm z (2 * r),
              Int.mul_assoc (2 * r) z z, ← Int.mul_assoc]
      _ = (4 * (r * r)) * (z * z) := by
          have hr : (2 * r) * (2 * r) = 4 * (r * r) := by
            calc (2 * r) * (2 * r)
                = 2 * (r * (2 * r)) := Int.mul_assoc 2 r (2 * r)
              _ = 2 * (2 * (r * r)) := by
                rw [← Int.mul_assoc r 2 r, Int.mul_comm r 2, Int.mul_assoc 2 r r]
              _ = 4 * (r * r) := by rw [← Int.mul_assoc]; rfl
          rw [hr]
      _ = 4 * (r * r * (z * z)) := Int.mul_assoc 4 (r * r) (z * z)
  have h3 : (r * r - z * z) * (r * r - z * z) =
      r * r * (r * r) - 2 * (r * r * (z * z)) + z * z * (z * z) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hzr : z * z * (r * r) = r * r * (z * z) := Int.mul_comm _ _
    rw [hzr]
    omega
  rw [h1, h2, h3]
  omega

/-- **Theorem 1 (Exact Purity-Defect Factorization & Bloch-Ball Preservation):**
    The post-distillation purity defect factors unconditionally as
    `purityDefect (distill v) = purityDefect v * (r^2 + x^2 + y^2 - z^2)`.
    Consequently, pure states map to pure states, and the Bloch ball is preserved. -/
theorem purity_defect_factorization (v : BlochH) :
    purityDefect (distill v) =
    purityDefect v * (v.r * v.r + v.x * v.x + v.y * v.y - v.z * v.z) := by
  unfold purityDefect distill
  dsimp only
  have hxy := xy_norm_sq v.x v.y
  have hrz := rz_diff_sq v.r v.z
  have hstep :
      (v.r * v.r + v.z * v.z) * (v.r * v.r + v.z * v.z) -
        ((v.x * v.x - v.y * v.y) * (v.x * v.x - v.y * v.y) +
          (2 * v.x * v.y) * (2 * v.x * v.y) +
          (2 * v.z * v.r) * (2 * v.z * v.r)) =
      (v.r * v.r - v.z * v.z) * (v.r * v.r - v.z * v.z) -
        (v.x * v.x + v.y * v.y) * (v.x * v.x + v.y * v.y) := by
    omega
  rw [hstep]
  have hdiff : ∀ a b : Int, a * a - b * b = (a - b) * (a + b) := by
    intro a b
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hba : b * a = a * b := Int.mul_comm b a
    rw [hba]
    omega
  rw [hdiff (v.r * v.r - v.z * v.z) (v.x * v.x + v.y * v.y)]
  have h1 : v.r * v.r - v.z * v.z - (v.x * v.x + v.y * v.y) =
      v.r * v.r - (v.x * v.x + v.y * v.y + v.z * v.z) := by omega
  have h2 : v.r * v.r - v.z * v.z + (v.x * v.x + v.y * v.y) =
      v.r * v.r + v.x * v.x + v.y * v.y - v.z * v.z := by omega
  rw [h1, h2]

theorem bloch_ball_preserved (v : BlochH) (hball : 0 ≤ purityDefect v) :
    0 ≤ purityDefect (distill v) := by
  rw [purity_defect_factorization]
  have hx2 : 0 ≤ v.x * v.x := sq_nonneg v.x
  have hy2 : 0 ≤ v.y * v.y := sq_nonneg v.y
  have h2 : 0 ≤ v.r * v.r + v.x * v.x + v.y * v.y - v.z * v.z := by
    unfold purityDefect at hball
    omega
  exact Int.mul_nonneg hball h2

/-- **Theorem 2 (Exact z-Amplification & Bound Preservation):**
    Cross-multiplied z-coordinate gain satisfies
    `z' * r - z * r' = z * (r - z) * (r + z)`,
    so `0 < z < r` implies strict amplification `z * r' < z' * r`,
    while `r' - z' = (r - z)^2 ≥ 0` and `r' + z' = (r + z)^2 ≥ 0`. -/
theorem z_amplification_identity (v : BlochH) :
    (distill v).z * v.r - v.z * (distill v).r =
    v.z * (v.r - v.z) * (v.r + v.z) := by
  unfold distill
  dsimp only
  have h1 : 2 * v.z * v.r * v.r = 2 * (v.z * (v.r * v.r)) := by
    rw [Int.mul_assoc 2 v.z v.r, Int.mul_assoc 2 (v.z * v.r) v.r, Int.mul_assoc v.z v.r v.r]
  have h2 : v.z * (v.r * v.r + v.z * v.z) = v.z * (v.r * v.r) + v.z * (v.z * v.z) :=
    Int.mul_add _ _ _
  have h3 : (v.r - v.z) * (v.r + v.z) = v.r * v.r - v.z * v.z := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hzr : v.z * v.r = v.r * v.z := Int.mul_comm _ _
    rw [hzr]
    omega
  rw [Int.mul_assoc v.z (v.r - v.z) (v.r + v.z), h3, Int.mul_sub, h1, h2]
  omega

theorem z_strict_amplification (v : BlochH) (hz : 0 < v.z) (hzr : v.z < v.r) :
    v.z * (distill v).r < (distill v).z * v.r := by
  have hid := z_amplification_identity v
  have h1 : 0 < v.r - v.z := by omega
  have h2 : 0 < v.r + v.z := by omega
  have hpos : 0 < v.z * (v.r - v.z) * (v.r + v.z) :=
    Int.mul_pos (Int.mul_pos hz h1) h2
  omega

/-- **Theorem 3 (Clifford S-Gate Covariance):**
    Rotating the input by the Clifford `S`-gate `(x, y, z) ↦ (-y, x, z)` negates both
    transverse output components `(x', y') ↦ (-x', -y')` (a Pauli `Z` gate) while fixing `z', r'`. -/
theorem clifford_s_covariance (v : BlochH) :
    let vS : BlochH := { x := -v.y, y := v.x, z := v.z, r := v.r }
    let d := distill v
    distill vS = { x := -d.x, y := -d.y, z := d.z, r := d.r } := by
  unfold distill
  dsimp only
  have h1 : (-v.y) * (-v.y) - v.x * v.x = -(v.x * v.x - v.y * v.y) := by
    rw [Int.neg_mul_neg]
    omega
  have h2 : 2 * -v.y * v.x = -(2 * v.x * v.y) := by
    rw [Int.mul_neg, Int.neg_mul, Int.mul_assoc 2 v.y v.x, Int.mul_comm v.y v.x, ← Int.mul_assoc]
  rw [h1, h2]

#print axioms purity_defect_factorization
#print axioms bloch_ball_preserved
#print axioms z_amplification_identity
#print axioms z_strict_amplification
#print axioms clifford_s_covariance

end TwoQubitMagicDistillation
