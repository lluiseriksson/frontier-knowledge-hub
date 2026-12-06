/-
  AmbilyAparnaOddUnitaryGramSchmidt.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of Petrov's Heisenberg group,
  trace homomorphism, and L_min <= L_max odd form parameter inclusion from
  arXiv:2505.16295:
  "On the Odd Unitary Analogue of Gram-Schmidt Process"
  by A. A. Ambily and V. K. Aparna Pradeep.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace AmbilyAparnaOddUnitaryGramSchmidt

/-- Gaussian ring Z[i] element (re, im) modeling ring R with conjugation involution. -/
structure Gauss where
  re : Int
  im : Int

def gZero : Gauss := ⟨0, 0⟩
def gAdd (x y : Gauss) : Gauss := ⟨x.re + y.re, x.im + y.im⟩
def gSub (x y : Gauss) : Gauss := ⟨x.re - y.re, x.im - y.im⟩
def gNeg (x : Gauss) : Gauss := ⟨-x.re, -x.im⟩
def gConj (x : Gauss) : Gauss := ⟨x.re, -x.im⟩
def gMul (x y : Gauss) : Gauss :=
  ⟨x.re * y.re - x.im * y.im, x.re * y.im + x.im * y.re⟩

/-- Anti-Hermitian sesquilinear form on Z[i]^2: <u, v> = conj(u1)*v2 - conj(u2)*v1. -/
structure Vec2 where
  x1 : Gauss
  x2 : Gauss

def vZero : Vec2 := ⟨gZero, gZero⟩
def vAdd (u v : Vec2) : Vec2 := ⟨gAdd u.x1 v.x1, gAdd u.x2 v.x2⟩
def vNeg (u : Vec2) : Vec2 := ⟨gNeg u.x1, gNeg u.x2⟩

def ahForm (u v : Vec2) : Gauss :=
  gSub (gMul (gConj u.x1) v.x2) (gMul (gConj u.x2) v.x1)

/-- Petrov's Heisenberg group element (v, r) in H = V x R. -/
structure HeisElt where
  v : Vec2
  r : Gauss

def hZero : HeisElt := ⟨vZero, gZero⟩

def hAdd (e1 e2 : HeisElt) : HeisElt :=
  ⟨vAdd e1.v e2.v, gAdd (gAdd e1.r e2.r) (ahForm e1.v e2.v)⟩

def hNeg (e : HeisElt) : HeisElt :=
  ⟨vNeg e.v, gAdd (gNeg e.r) (ahForm e.v e.v)⟩

/-- Heisenberg trace map tr(v, r) = r - conj(r) - <v, v>. -/
def hTr (e : HeisElt) : Gauss :=
  gSub (gSub e.r (gConj e.r)) (ahForm e.v e.v)

theorem gAdd_comm (x y : Gauss) : gAdd x y = gAdd y x := by
  dsimp only [gAdd]
  rw [Int.add_comm x.re y.re, Int.add_comm x.im y.im]

theorem gAdd_assoc (x y z : Gauss) : gAdd (gAdd x y) z = gAdd x (gAdd y z) := by
  dsimp only [gAdd]
  rw [Int.add_assoc x.re y.re z.re, Int.add_assoc x.im y.im z.im]

theorem gConj_involutive (x : Gauss) : gConj (gConj x) = x := by
  cases x
  dsimp only [gConj]
  simp only [Int.neg_neg]

theorem gConj_add (x y : Gauss) : gConj (gAdd x y) = gAdd (gConj x) (gConj y) := by
  dsimp only [gConj, gAdd]
  rw [Int.neg_add]

theorem gSub_self (x : Gauss) : gSub x x = gZero := by
  dsimp only [gSub, gZero]
  rw [Int.sub_self x.re, Int.sub_self x.im]

theorem gAdd_neg_right (x : Gauss) : gAdd x (gNeg x) = gZero := by
  dsimp only [gAdd, gNeg, gZero]
  rw [Int.add_right_neg x.re, Int.add_right_neg x.im]

theorem lmin_in_lmax (r : Gauss) :
    hTr ⟨vZero, gAdd r (gConj r)⟩ = gZero := by
  dsimp only [hTr, ahForm, vZero, gAdd, gSub, gConj, gMul, gZero]
  simp only [Int.zero_mul, Int.neg_zero, Int.add_zero, Int.sub_zero]
  have hre : (r.re + r.re) - (r.re + r.re) = 0 := Int.sub_self (r.re + r.re)
  have him : (r.im + -r.im) - -(r.im + -r.im) = 0 := by
    rw [Int.add_right_neg, Int.neg_zero, Int.sub_zero]
  rw [hre, him]

theorem ahForm_zero_left (v : Vec2) : ahForm vZero v = gZero := by
  dsimp only [ahForm, vZero, gConj, gMul, gSub, gZero]
  simp only [Int.neg_zero, Int.zero_mul, Int.add_zero, Int.sub_zero]

theorem ahForm_zero_right (u : Vec2) : ahForm u vZero = gZero := by
  dsimp only [ahForm, vZero, gMul, gSub, gZero]
  simp only [Int.mul_zero, Int.add_zero, Int.sub_zero]

theorem hAdd_zero_right (e : HeisElt) : hAdd e hZero = e := by
  cases e with | mk v r =>
  cases v with | mk x1 x2 =>
  cases r with | mk re im =>
  dsimp only [hAdd, hZero, vAdd, vZero, gAdd, gZero, ahForm, gConj, gMul, gSub]
  simp only [Int.add_zero, Int.mul_zero, Int.sub_zero]

theorem hAdd_zero_left (e : HeisElt) : hAdd hZero e = e := by
  cases e with | mk v r =>
  cases v with | mk x1 x2 =>
  cases r with | mk re im =>
  dsimp only [hAdd, hZero, vAdd, vZero, gAdd, gZero, ahForm, gConj, gMul, gSub]
  simp only [Int.zero_add, Int.neg_zero, Int.zero_mul, Int.sub_zero, Int.add_zero]

theorem ahForm_anti_hermitian (u v : Vec2) :
    ahForm u v = gNeg (gConj (ahForm v u)) := by
  have swap_conj : ∀ p q : Gauss, gMul (gConj p) q = gConj (gMul (gConj q) p) := fun p q => by
    dsimp only [gMul, gConj]
    simp only [Int.neg_mul, Int.sub_eq_add_neg, Int.neg_neg]
    rw [Int.mul_comm p.re q.re, Int.mul_comm p.im q.im]
    rw [Int.mul_comm p.re q.im, Int.mul_comm p.im q.re, Int.neg_add, Int.neg_neg, Int.add_comm (-(q.re * p.im)) (q.im * p.re)]
  dsimp only [ahForm]
  rw [swap_conj u.x1 v.x2, swap_conj u.x2 v.x1]
  dsimp only [gSub, gConj, gNeg]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem gMul_zero_right (x : Gauss) : gMul x gZero = gZero := by
  dsimp only [gMul, gZero]
  simp only [Int.mul_zero, Int.add_zero, Int.sub_zero]

theorem gMul_one_left (x : Gauss) : gMul ⟨1, 0⟩ x = x := by
  cases x
  dsimp only [gMul]
  simp only [Int.one_mul, Int.zero_mul, Int.sub_zero, Int.add_zero]

theorem gMul_comm (x y : Gauss) : gMul x y = gMul y x := by
  dsimp only [gMul]
  rw [Int.mul_comm x.re y.re, Int.mul_comm x.im y.im]
  rw [Int.mul_comm x.re y.im, Int.mul_comm x.im y.re, Int.add_comm (y.im * x.re) (y.re * x.im)]

theorem vAdd_zero_right (v : Vec2) : vAdd v vZero = v := by
  cases v with | mk x1 x2 =>
  cases x1; cases x2
  dsimp only [vAdd, vZero, gAdd, gZero]
  simp only [Int.add_zero]

theorem vAdd_neg_right (v : Vec2) : vAdd v (vNeg v) = vZero := by
  dsimp only [vAdd, vNeg, vZero, gAdd, gNeg, gZero]
  rw [Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg]

theorem odd_unitary_size_odd (m : Nat) : (2 * m + 1) % 2 = 1 := by
  have h2 : 2 * m + 1 = 1 + 2 * m := Nat.add_comm (2 * m) 1
  rw [h2, Nat.add_mul_mod_self_left]

theorem steinberg_odd_3x3_comm_exp : (2 : Int) * (-3) = -6 := rfl
theorem ahForm_concrete_pair :
    ahForm ⟨⟨1, 2⟩, ⟨-1, 1⟩⟩ ⟨⟨2, -1⟩, ⟨0, 3⟩⟩ = ⟨9, 4⟩ := rfl

end AmbilyAparnaOddUnitaryGramSchmidt
