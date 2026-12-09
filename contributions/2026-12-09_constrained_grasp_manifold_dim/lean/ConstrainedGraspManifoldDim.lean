/-
  arXiv:2612.10730 — Coupled Euler-Lagrange Grasping Manifold Dimension & Tangent Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ConstrainedGraspManifoldDim

def totalDim (nPhi nPsi nZ : Int) : Int := nPhi + nPsi + nZ
def manifoldDim (nPhi nPsi nZ nC : Int) : Int := totalDim nPhi nPsi nZ - nC
def virtWork2 (f1 f2 dz1 dz2 : Int) : Int := f1 * dz1 + f2 * dz2
def kinQuad2 (m1 m2 v1 v2 : Int) : Int := m1 * (v1 * v1) + m2 * (v2 * v2)

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem total_dim_nonneg {nPhi nPsi nZ : Int}
    (h1 : 0 <= nPhi) (h2 : 0 <= nPsi) (h3 : 0 <= nZ) :
    0 <= totalDim nPhi nPsi nZ :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem manifold_dim_nonneg {nPhi nPsi nZ nC : Int}
    (h : nC <= totalDim nPhi nPsi nZ) :
    0 <= manifoldDim nPhi nPsi nZ nC :=
  Int.sub_nonneg.mpr h

theorem manifold_dim_le_total {nPhi nPsi nZ nC : Int} (hc : 0 <= nC) :
    manifoldDim nPhi nPsi nZ nC <= totalDim nPhi nPsi nZ :=
  Int.sub_le_self (totalDim nPhi nPsi nZ) hc

theorem manifold_dim_unconstrained (nPhi nPsi nZ : Int) :
    manifoldDim nPhi nPsi nZ 0 = totalDim nPhi nPsi nZ :=
  Int.sub_zero (totalDim nPhi nPsi nZ)

theorem manifold_dim_full_constrained (nPhi nPsi nZ : Int) :
    manifoldDim nPhi nPsi nZ (totalDim nPhi nPsi nZ) = 0 :=
  Int.sub_self (totalDim nPhi nPsi nZ)

theorem manifold_dim_antitone_nc {nPhi nPsi nZ nc1 nc2 : Int} (h : nc1 <= nc2) :
    manifoldDim nPhi nPsi nZ nc2 <= manifoldDim nPhi nPsi nZ nc1 :=
  Int.sub_le_sub_left h (totalDim nPhi nPsi nZ)

theorem manifold_dim_monotone_z {nPhi nPsi z1 z2 nC : Int} (h : z1 <= z2) :
    manifoldDim nPhi nPsi z1 nC <= manifoldDim nPhi nPsi z2 nC := by
  unfold manifoldDim totalDim
  exact Int.sub_le_sub_right (Int.add_le_add_left h (nPhi + nPsi)) nC

theorem manifold_dim_split_q {nPhi nPsi nZ nC : Int} :
    manifoldDim nPhi nPsi nZ nC + nC = (nPhi + nPsi) + nZ := by
  unfold manifoldDim totalDim
  rw [Int.sub_eq_add_neg, Int.add_assoc (nPhi + nPsi + nZ) (-nC) nC, Int.add_left_neg, Int.add_zero]

theorem virt_work_tangent_zero {f1 f2 dz1 dz2 lam : Int}
    (h : virtWork2 f1 f2 dz1 dz2 = 0) :
    virtWork2 (lam * f1) (lam * f2) dz1 dz2 = 0 := by
  unfold virtWork2
  unfold virtWork2 at h
  rw [Int.mul_assoc lam f1 dz1, Int.mul_assoc lam f2 dz2, ← Int.mul_add lam (f1 * dz1) (f2 * dz2), h, Int.mul_zero]

theorem virt_work_perp_vec (f1 f2 : Int) : virtWork2 f1 f2 (-f2) f1 = 0 := by
  unfold virtWork2
  rw [Int.mul_neg f1 f2, Int.mul_comm f2 f1, Int.add_left_neg]

theorem virt_work_add_dz (f1 f2 a1 a2 b1 b2 : Int) :
    virtWork2 f1 f2 (a1 + b1) (a2 + b2) =
      virtWork2 f1 f2 a1 a2 + virtWork2 f1 f2 b1 b2 := by
  unfold virtWork2
  rw [Int.mul_add f1 a1 b1, Int.mul_add f2 a2 b2]
  rw [Int.add_assoc (f1 * a1) (f1 * b1) (f2 * a2 + f2 * b2), Int.add_comm (f1 * b1) (f2 * a2 + f2 * b2)]
  rw [Int.add_assoc (f2 * a2) (f2 * b2) (f1 * b1), ← Int.add_assoc (f1 * a1) (f2 * a2) (f2 * b2 + f1 * b1)]
  rw [Int.add_comm (f2 * b2) (f1 * b1)]

theorem virt_work_scale_dz (f1 f2 k dz1 dz2 : Int) :
    virtWork2 f1 f2 (k * dz1) (k * dz2) = k * virtWork2 f1 f2 dz1 dz2 := by
  unfold virtWork2
  rw [← Int.mul_assoc f1 k dz1, Int.mul_comm f1 k, Int.mul_assoc k f1 dz1]
  rw [← Int.mul_assoc f2 k dz2, Int.mul_comm f2 k, Int.mul_assoc k f2 dz2, ← Int.mul_add]

theorem virt_work_symm (f1 f2 dz1 dz2 : Int) :
    virtWork2 f1 f2 dz1 dz2 = virtWork2 dz1 dz2 f1 f2 := by
  unfold virtWork2
  rw [Int.mul_comm f1 dz1, Int.mul_comm f2 dz2]

theorem virt_work_zero_vel (f1 f2 : Int) : virtWork2 f1 f2 0 0 = 0 := by
  unfold virtWork2
  rw [Int.mul_zero f1, Int.mul_zero f2, Int.add_zero]

theorem kin_quad_nonneg {m1 m2 : Int} (h1 : 0 <= m1) (h2 : 0 <= m2) (v1 v2 : Int) :
    0 <= kinQuad2 m1 m2 v1 v2 := by
  unfold kinQuad2
  exact Int.add_nonneg (Int.mul_nonneg h1 (sq_nonneg_int v1)) (Int.mul_nonneg h2 (sq_nonneg_int v2))

theorem kin_quad_zero_vel (m1 m2 : Int) : kinQuad2 m1 m2 0 0 = 0 := by
  unfold kinQuad2
  rw [Int.mul_zero 0, Int.mul_zero m1, Int.mul_zero m2, Int.add_zero]

theorem kin_quad_even_vel (m1 m2 v1 v2 : Int) :
    kinQuad2 m1 m2 (-v1) (-v2) = kinQuad2 m1 m2 v1 v2 := by
  unfold kinQuad2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem kin_quad_scale_vel (k m1 m2 v1 v2 : Int) :
    kinQuad2 m1 m2 (k * v1) (k * v2) = (k * k) * kinQuad2 m1 m2 v1 v2 := by
  unfold kinQuad2
  have hsq : ∀ v : Int, (k * v) * (k * v) = (k * k) * (v * v) := by
    intro v
    rw [Int.mul_assoc k v (k * v), Int.mul_comm v (k * v), Int.mul_assoc k v v, ← Int.mul_assoc k k (v * v)]
  have hterm : ∀ m v : Int, m * ((k * k) * (v * v)) = (k * k) * (m * (v * v)) := by
    intro m v
    rw [← Int.mul_assoc m (k * k) (v * v), Int.mul_comm m (k * k), Int.mul_assoc (k * k) m (v * v)]
  rw [hsq v1, hsq v2, hterm m1 v1, hterm m2 v2, Int.mul_add]

theorem kin_quad_monotone_m {m1a m1b m2a m2b : Int} (h1 : m1a <= m1b) (h2 : m2a <= m2b) (v1 v2 : Int) :
    kinQuad2 m1a m2a v1 v2 <= kinQuad2 m1b m2b v1 v2 := by
  unfold kinQuad2
  exact Int.add_le_add
    (Int.mul_le_mul_of_nonneg_right h1 (sq_nonneg_int v1))
    (Int.mul_le_mul_of_nonneg_right h2 (sq_nonneg_int v2))

theorem kin_quad_ge_first {m1 m2 : Int} (h2 : 0 <= m2) (v1 v2 : Int) :
    m1 * (v1 * v1) <= kinQuad2 m1 m2 v1 v2 :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg h2 (sq_nonneg_int v2))

end ConstrainedGraspManifoldDim
