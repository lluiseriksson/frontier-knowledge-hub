/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2605.25576
  (Apurba Das: Factorizations, classifying complements problem and deformation maps for Lie-Yamaguti algebras).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DasLieYamagutiDeformationMaps

structure V3 where
  x : Int
  y : Int
  z : Int
  deriving DecidableEq

def vZero : V3 := ⟨0, 0, 0⟩
def vAdd (u v : V3) : V3 := ⟨u.x + v.x, u.y + v.y, u.z + v.z⟩
def vNeg (u : V3) : V3 := ⟨-u.x, -u.y, -u.z⟩
def vSub (u v : V3) : V3 := vAdd u (vNeg v)

def e0 : V3 := ⟨1, 0, 0⟩
def e1 : V3 := ⟨0, 1, 0⟩
def e2 : V3 := ⟨0, 0, 1⟩

/-- Left Leibniz multiplication x o y on 3D vector space: e0 o e0 = e2, e0 o e1 = e2. -/
def leibProd (u v : V3) : V3 :=
  ⟨0, 0, u.x * (v.x + v.y)⟩

/-- Induced LYA binary bracket [u, v] = u o v - v o u (Example 2.4). -/
def leibBr (u v : V3) : V3 :=
  vSub (leibProd u v) (leibProd v u)

/-- Induced LYA ternary bracket [[u, v, w]] = -(u o v) o w (eq leib-ly). -/
def leibTr (u v w : V3) : V3 :=
  vNeg (leibProd (leibProd u v) w)

/-- 2D affine Lie-Yamaguti algebra embedded in V3 (z=0): [e0,e1]=e1, [[u,v,w]]=[[u,v],w]. -/
def affBr (u v : V3) : V3 :=
  ⟨0, u.x * v.y - u.y * v.x, 0⟩

def affTr (u v w : V3) : V3 :=
  affBr (affBr u v) w

/-- Relative Rota-Baxter operator R of weight 0 on affine adjoint rep: R(x,y,0) = (x,0,0). -/
def rotaR (u : V3) : V3 :=
  ⟨u.x, 0, 0⟩

/-- Deformation map R' sending (x,y,0) -> (0,x,0) also satisfies RB weight 0. -/
def rotaR2 (u : V3) : V3 :=
  ⟨0, u.x, 0⟩

/-- Induced binary operation [a,b]_R = [R(a), b] - [R(b), a] (Theorem thm-induced). -/
def indBr (r : V3 → V3) (a b : V3) : V3 :=
  vSub (affBr (r a) b) (affBr (r b) a)

/-- Induced ternary operation [[a,b,c]]_R = [[R(a),R(b),c]] + [[a,R(b),R(c)]] - [[b,R(a),R(c)]]. -/
def indTr (r : V3 → V3) (a b c : V3) : V3 :=
  vAdd (affTr (r a) (r b) c) (vSub (affTr a (r b) (r c)) (affTr b (r a) (r c)))

/-- Induced representation (psi_r)_a x = [r a, x] + r [x, a] (Theorem thm-induced ii). -/
def psiR (r : V3 → V3) (a x : V3) : V3 :=
  vAdd (affBr (r a) x) (r (affBr x a))

-- 1
theorem leib_identity (a b c : V3) :
    leibProd a (leibProd b c) = vAdd (leibProd (leibProd a b) c) (leibProd b (leibProd a c)) := by
  simp [leibProd, vAdd]

-- 2
theorem leib_br_skew (a b : V3) :
    vAdd (leibBr a b) (leibBr b a) = vZero := by
  cases a with | mk ax ay az =>
  cases b with | mk bx by_ bz =>
  simp only [leibBr, leibProd, vSub, vAdd, vNeg, vZero]
  have swap0 : ∀ p q : Int, (p + -q) + (q + -p) = 0 := fun p q => by
    rw [Int.add_assoc p (-q) (q + -p), ← Int.add_assoc (-q) q (-p), Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  exact congrArg (V3.mk 0 0) (swap0 (ax * (bx + by_)) (bx * (ax + ay)))

-- 3
theorem leib_tr_zero (a b c : V3) :
    leibTr a b c = vZero := by
  cases a; cases b; cases c
  simp [leibTr, leibProd, vNeg, vZero]

-- 4
theorem leib_lya_id1 (a b c : V3) :
    vAdd (vAdd (leibBr (leibBr a b) c) (leibBr (leibBr b c) a))
      (vAdd (leibBr (leibBr c a) b)
        (vAdd (leibTr a b c) (vAdd (leibTr b c a) (leibTr c a b)))) = vZero := by
  cases a; cases b; cases c
  simp [leibBr, leibTr, leibProd, vSub, vAdd, vNeg, vZero]

-- 5
theorem aff_br_skew (a b : V3) :
    vAdd (affBr a b) (affBr b a) = vZero := by
  cases a with | mk ax ay az =>
  cases b with | mk bx by_ bz =>
  simp only [affBr, vAdd, vZero, Int.add_zero]
  rw [Int.mul_comm bx ay, Int.mul_comm by_ ax, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have swap0 : ∀ p q : Int, (p + -q) + (q + -p) = 0 := fun p q => by
    rw [Int.add_assoc p (-q) (q + -p), ← Int.add_assoc (-q) q (-p), Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  exact congrArg (fun k : Int => V3.mk 0 k 0) (swap0 (ax * by_) (ay * bx))

-- 6
theorem aff_br_self_zero (a : V3) : affBr a a = vZero := by
  cases a
  simp [affBr, vZero]
  rw [Int.mul_comm _ _, Int.sub_self]

-- 7
theorem aff_tr_skew (a b c : V3) :
    vAdd (affTr a b c) (affTr b a c) = vZero := by
  cases a with | mk ax ay az =>
  cases b with | mk bx by_ bz =>
  cases c with | mk cx cy cz =>
  simp only [affTr, affBr, vAdd, vZero, Int.zero_add, Int.zero_mul, Int.zero_sub]
  have swap0 : ∀ p q : Int, (p + -q) + (q + -p) = 0 := fun p q => by
    rw [Int.add_assoc p (-q) (q + -p), ← Int.add_assoc (-q) q (-p), Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  have negpair : ∀ u v w : Int, u + v = 0 → -(u * w) + -(v * w) = 0 := fun u v w h => by
    rw [← Int.neg_mul, ← Int.neg_mul, ← Int.add_mul, ← Int.neg_add, h, Int.neg_zero, Int.zero_mul]
  have hsum : (ax * by_ - ay * bx) + (bx * ay - by_ * ax) = 0 := by
    rw [Int.mul_comm bx ay, Int.mul_comm by_ ax, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact swap0 (ax * by_) (ay * bx)
  exact congrArg (fun k : Int => V3.mk 0 k 0) (negpair (ax * by_ - ay * bx) (bx * ay - by_ * ax) cx hsum)

-- 8
theorem aff_tr_explicit (a b c : V3) :
    affTr a b c = ⟨0, -(a.x * b.y - a.y * b.x) * c.x, 0⟩ := by
  cases a; cases b; cases c
  simp only [affTr, affBr, Int.zero_mul, Int.zero_sub, Int.neg_mul]

-- 9
theorem aff_lya_id1_basis010 :
    vAdd (vAdd (affBr (affBr e0 e1) e0) (affBr (affBr e1 e0) e0))
      (vAdd (affBr (affBr e0 e0) e1)
        (vAdd (affTr e0 e1 e0) (vAdd (affTr e1 e0 e0) (affTr e0 e0 e1)))) = vZero := by
  decide

-- 10
theorem aff_lya_id1_basis011 :
    vAdd (vAdd (affBr (affBr e0 e1) e1) (affBr (affBr e1 e1) e0))
      (vAdd (affBr (affBr e1 e0) e1)
        (vAdd (affTr e0 e1 e1) (vAdd (affTr e1 e1 e0) (affTr e1 e0 e1)))) = vZero := by
  decide

-- 11
theorem aff_lya_id2_basis :
    vAdd (vAdd (affTr (affBr e0 e1) e0 e1) (affTr (affBr e1 e0) e0 e1))
      (affTr (affBr e0 e0) e1 e1) = vZero := by
  decide

-- 12
theorem aff_lya_id3_basis :
    affTr e0 e1 (affBr e0 e1) = vAdd (affBr (affTr e0 e1 e0) e1) (affBr e0 (affTr e0 e1 e1)) := by
  decide

-- 13
theorem aff_lya_id4_basis :
    affTr e0 e1 (affTr e0 e1 e0) =
      vAdd (affTr (affTr e0 e1 e0) e1 e0)
        (vAdd (affTr e0 (affTr e0 e1 e1) e0) (affTr e0 e1 (affTr e0 e1 e0))) := by
  decide

-- 14
theorem rotaR_defor1 (a b : V3) :
    affBr (rotaR a) (rotaR b) = rotaR (indBr rotaR a b) := by
  cases a; cases b
  simp [rotaR, indBr, affBr, vSub, vAdd, vNeg]

-- 15
theorem rotaR_defor2 (a b c : V3) :
    affTr (rotaR a) (rotaR b) (rotaR c) = rotaR (indTr rotaR a b c) := by
  cases a; cases b; cases c
  simp [rotaR, indTr, affTr, affBr, vSub, vAdd, vNeg]

-- 16
theorem rotaR2_defor1 (a b : V3) :
    affBr (rotaR2 a) (rotaR2 b) = rotaR2 (indBr rotaR2 a b) := by
  cases a; cases b
  simp [rotaR2, indBr, affBr, vSub, vAdd, vNeg]

-- 17
theorem rotaR2_defor2 (a b c : V3) :
    affTr (rotaR2 a) (rotaR2 b) (rotaR2 c) = rotaR2 (indTr rotaR2 a b c) := by
  cases a; cases b; cases c
  simp [rotaR2, indTr, affTr, affBr, vSub, vAdd, vNeg]

-- 18
theorem induced_br_rotaR_explicit (a b : V3) :
    indBr rotaR a b = ⟨0, a.x * b.y - b.x * a.y, 0⟩ := by
  cases a with | mk ax ay az =>
  cases b with | mk bx by_ bz =>
  simp only [indBr, rotaR, affBr, vSub, vAdd, vNeg, Int.zero_mul, Int.sub_zero]
  rw [Int.neg_zero, Int.add_zero, ← Int.sub_eq_add_neg]

-- 19
theorem induced_tr_rotaR_nontrivial :
    indTr rotaR e0 e1 e0 = ⟨0, -1, 0⟩ := by
  decide

-- 20
theorem induced_rep_psiR_on_e0_e1 :
    psiR rotaR e0 e1 = e1 ∧ psiR rotaR e1 e0 = vZero := by
  decide

end DasLieYamagutiDeformationMaps
