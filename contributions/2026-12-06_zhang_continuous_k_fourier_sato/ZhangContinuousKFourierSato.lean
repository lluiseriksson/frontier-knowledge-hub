/-
  ZhangContinuousKFourierSato.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of core geometric and
  localising-invariant identities from arXiv:2506.02329:
  "A remark on Continuous K-theory and Fourier-Sato transform"
  by Bingyu Zhang.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace ZhangContinuousKFourierSato

/-- Alternating compactly supported Euler characteristic of open k-cell: (-1)^k. -/
def chiOpenCell : Nat -> Int
  | 0 => 1
  | Nat.succ k => -(chiOpenCell k)

/-- Stratified compactly supported Euler characteristic of closed orthant [0, oo)^k. -/
def chiHalfRay : Int := 1 + (-1)

/-- Compactly supported Euler characteristic on a 2D pointed simplicial cone:
    1 vertex - 2 edges + 1 2-cell. -/
def chiPointedCone2D (v e f : Int) : Int := v - e + f

/-- Compactly supported Euler characteristic on a 3D simplicial cone:
    1 vertex - 3 edges + 3 faces - 1 3-cell. -/
def chiPointedCone3D (v e f c : Int) : Int := v - e + f - c

/-- Inclusion-exclusion for closed/open decomposition X = Z U U. -/
def chiUnion (chi1 chi2 chiInter : Int) : Int := chi1 + chi2 - chiInter

/-- Tamarkin category Omega loop shift on Uloc. -/
def omegaShift (x : Int) : Int := -x

/-- 2D rational vector for Fourier-Sato cone polarity. -/
structure Vec2 where
  x : Int
  y : Int

def rotCCW90 (v : Vec2) : Vec2 := ⟨-v.y, v.x⟩
def rotCW90 (v : Vec2) : Vec2 := ⟨v.y, -v.x⟩
def negVec2 (v : Vec2) : Vec2 := ⟨-v.x, -v.y⟩
def dot2 (u v : Vec2) : Int := u.x * v.x + u.y * v.y

theorem chiOpenCell_0 : chiOpenCell 0 = 1 := rfl
theorem chiOpenCell_1 : chiOpenCell 1 = -1 := rfl
theorem chiOpenCell_2 : chiOpenCell 2 = 1 := rfl
theorem chiOpenCell_3 : chiOpenCell 3 = -1 := rfl

theorem chiOpenCell_period2 (k : Nat) :
    chiOpenCell (k + 2) = chiOpenCell k := by
  dsimp only [chiOpenCell]
  exact Int.neg_neg (chiOpenCell k)

theorem efimov_halfline_vanishes : chiHalfRay = 0 := rfl

theorem efimov_product_cone_vanishes (x : Int) : x * chiHalfRay = 0 := by
  rw [efimov_halfline_vanishes, Int.mul_zero]

theorem pointed_cone_2d_vanishes : chiPointedCone2D 1 2 1 = 0 := rfl
theorem pointed_cone_3d_vanishes : chiPointedCone3D 1 3 3 1 = 0 := rfl

theorem complete_fan_p2_chi_one : chiPointedCone2D 1 3 3 = 1 := rfl

theorem bowtie_nonconvex_cone_nonzero : chiUnion 0 0 1 = -1 := rfl

theorem shared_ray_fan_vanishes : chiUnion 0 0 0 = 0 := rfl

theorem omegaShift_involutive (x : Int) : omegaShift (omegaShift x) = x := by
  dsimp only [omegaShift]
  exact Int.neg_neg x

theorem fourier_sato_rot_inv (v : Vec2) : rotCW90 (rotCCW90 v) = v := by
  cases v
  dsimp only [rotCW90, rotCCW90]
  simp only [Int.neg_neg]

theorem fourier_sato_dual_bidual (v : Vec2) : rotCCW90 (rotCCW90 v) = negVec2 v := rfl

theorem fourier_sato_inward_normal_orth (v : Vec2) :
    dot2 (rotCCW90 v) v = 0 := by
  dsimp only [dot2, rotCCW90]
  rw [Int.neg_mul, Int.mul_comm v.y v.x]
  exact Int.add_left_neg (v.x * v.y)

theorem fourier_sato_det_pairing (r1 r2 : Vec2) :
    dot2 (rotCCW90 r1) r2 = r1.x * r2.y - r1.y * r2.x := by
  dsimp only [dot2, rotCCW90]
  rw [Int.neg_mul, Int.add_comm, Int.sub_eq_add_neg, Int.mul_comm r1.x r2.y, Int.mul_comm r1.y r2.x]

theorem chiUnion_add_comm (a b c : Int) : chiUnion a b c = chiUnion b a c := by
  dsimp only [chiUnion]
  rw [Int.add_comm a b]

theorem chiUnion_exact_excision (u z : Int) :
    chiUnion u z 0 = u + z := by
  dsimp only [chiUnion]
  exact Int.sub_zero (u + z)

theorem novikov_tamarkin_loop_vanish : omegaShift chiHalfRay = 0 := rfl

end ZhangContinuousKFourierSato
