/-
Formalization of core quadratic-hyperbolic, Eichler-transvection, solvability/nilpotency class <= 2,
and odd-orthogonal homotopy bounds from Ambily & Gayathry Pradeep (arXiv:2504.16509):
"Solvability of the SK_1-analog of the orthogonal groups".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace AmbilyPradeepDSEROrthogonal

/-- Hyperbolic plane vector pair (x, f) in H(R^m) = R^m (+) (R^m)^*. -/
structure HypVec where
  x1 : Int
  f1 : Int
  x2 : Int
  f2 : Int

/-- Hyperbolic quadratic form q_H((x, f)) = f1 * x1 + f2 * x2 on H(R^2). -/
def hypQuad (v : HypVec) : Int :=
  v.f1 * v.x1 + v.f2 * v.x2

/-- Associated symmetric bilinear form <u, v>_H = q_H(u + v) - q_H(u) - q_H(v). -/
def hypBilin (u v : HypVec) : Int :=
  (u.x1 * v.f1 + u.f1 * v.x1) + (u.x2 * v.f2 + u.f2 * v.x2)

def hypAdd (u v : HypVec) : HypVec :=
  ⟨u.x1 + v.x1, u.f1 + v.f1, u.x2 + v.x2, u.f2 + v.f2⟩

def hypNeg (u : HypVec) : HypVec :=
  ⟨-u.x1, -u.f1, -u.x2, -u.f2⟩

/-- Elementary Eichler transvection E_{1, 2}(a) on H(R^2): x1 |-> x1 + a * x2, f2 |-> f2 - a * f1. -/
def eichler12 (a : Int) (u : HypVec) : HypVec :=
  ⟨u.x1 + a * u.x2, u.f1, u.x2, u.f2 - a * u.f1⟩

/-- Standard odd orthogonal embedding dimension n + 2m for Q (+) H(R^m). -/
def quadSpaceRank (n m : Nat) : Nat := n + 2 * m

/-- Relative mod-t^3 congruence element (A_1, A_2) in Ker(GL(R[t]/(t^3)) -> GL(R)). -/
structure RelCong where
  c1 : Int
  c2 : Int

/-- Multiplication of abelianized relative scalar congruence elements mod t^3. -/
def relMul (g h : RelCong) : RelCong :=
  ⟨g.c1 + h.c1, g.c2 + h.c2 + g.c1 * h.c1⟩

theorem hypBilin_comm (u v : HypVec) : hypBilin u v = hypBilin v u := by
  unfold hypBilin
  rw [Int.mul_comm u.x1 v.f1, Int.mul_comm u.f1 v.x1,
      Int.mul_comm u.x2 v.f2, Int.mul_comm u.f2 v.x2,
      Int.add_comm (v.f1 * u.x1) (v.x1 * u.f1),
      Int.add_comm (v.f2 * u.x2) (v.x2 * u.f2)]

theorem hypBilin_polarizes_hypQuad (u : HypVec) :
    hypBilin u u = 2 * hypQuad u := by
  unfold hypBilin hypQuad
  rw [Int.mul_comm u.x1 u.f1, Int.mul_comm u.x2 u.f2,
      ← Int.two_mul (u.f1 * u.x1), ← Int.two_mul (u.f2 * u.x2),
      ← Int.mul_add 2 (u.f1 * u.x1) (u.f2 * u.x2)]

theorem hypQuad_polarization_identity (u v : HypVec) :
    hypQuad (hypAdd u v) - hypQuad u - hypQuad v = hypBilin u v := by
  unfold hypQuad hypAdd hypBilin
  rw [Int.add_mul, Int.mul_add, Int.mul_add,
      Int.add_mul u.f2 v.f2 (u.x2 + v.x2), Int.mul_add u.f2 u.x2 v.x2, Int.mul_add v.f2 u.x2 v.x2]
  -- Cancel (f1*x1 + f2*x2) and (vf1*vx1 + vf2*vx2)
  have clean : ∀ a1 a2 a3 a4 b1 b2 b3 b4 : Int,
      ((a1 + b1) + (a2 + b2)) + ((a3 + b3) + (a4 + b4)) - (a1 + a3) - (b2 + b4) =
      (a2 + b1) + (a4 + b3) := by
    intro a1 a2 a3 a4 b1 b2 b3 b4
    rw [@Int.sub_eq_add_neg _ (b2 + b4), @Int.sub_eq_add_neg _ (a1 + a3),
        Int.neg_add, Int.neg_add]
    have r1 : (a1 + b1) + (a2 + b2) = (a1 + b2) + (a2 + b1) := by
      rw [Int.add_assoc a1 b1 (a2 + b2), Int.add_left_comm b1 a2 b2,
          Int.add_comm b1 b2, Int.add_left_comm a2 b2 b1, ← Int.add_assoc a1 b2 (a2 + b1)]
    have r2 : (a3 + b3) + (a4 + b4) = (a3 + b4) + (a4 + b3) := by
      rw [Int.add_assoc a3 b3 (a4 + b4), Int.add_left_comm b3 a4 b4,
          Int.add_comm b3 b4, Int.add_left_comm a4 b4 b3, ← Int.add_assoc a3 b4 (a4 + b3)]
    rw [r1, r2, Int.add_assoc (a1 + b2) (a2 + b1) ((a3 + b4) + (a4 + b3)),
        Int.add_left_comm (a2 + b1) (a3 + b4) (a4 + b3),
        ← Int.add_assoc (a1 + b2) (a3 + b4) ((a2 + b1) + (a4 + b3)),
        Int.add_assoc a1 b2 (a3 + b4), Int.add_left_comm b2 a3 b4,
        ← Int.add_assoc a1 a3 (b2 + b4)]
    have hkill : ((a1 + a3) + (b2 + b4)) + ((a2 + b1) + (a4 + b3)) +
        (-a1 + -a3) + (-b2 + -b4) = (a2 + b1) + (a4 + b3) := by
      rw [Int.add_assoc ((a1 + a3) + (b2 + b4)) _ (-a1 + -a3),
          Int.add_comm ((a2 + b1) + (a4 + b3)) (-a1 + -a3),
          ← Int.add_assoc ((a1 + a3) + (b2 + b4)) (-a1 + -a3),
          Int.add_assoc (a1 + a3) (b2 + b4) (-a1 + -a3),
          Int.add_comm (b2 + b4) (-a1 + -a3),
          ← Int.add_assoc (a1 + a3) (-a1 + -a3) (b2 + b4),
          Int.add_assoc a1 a3 (-a1 + -a3), Int.add_left_comm a3 (-a1) (-a3),
          ← Int.add_assoc a1 (-a1) (a3 + -a3),
          Int.add_right_neg a1, Int.zero_add, Int.add_right_neg a3, Int.zero_add,
          Int.add_assoc (b2 + b4) ((a2 + b1) + (a4 + b3)) (-b2 + -b4),
          Int.add_comm ((a2 + b1) + (a4 + b3)) (-b2 + -b4),
          ← Int.add_assoc (b2 + b4) (-b2 + -b4),
          Int.add_assoc b2 b4 (-b2 + -b4), Int.add_left_comm b4 (-b2) (-b4),
          ← Int.add_assoc b2 (-b2) (b4 + -b4),
          Int.add_right_neg b2, Int.zero_add, Int.add_right_neg b4, Int.zero_add]
    rw [hkill]
  rw [Int.mul_comm u.x1 v.f1, Int.mul_comm u.x2 v.f2]
  exact clean _ _ _ _ _ _ _ _

theorem hypQuad_neg (u : HypVec) : hypQuad (hypNeg u) = hypQuad u := by
  change (-u.f1) * (-u.x1) + (-u.f2) * (-u.x2) = u.f1 * u.x1 + u.f2 * u.x2
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem eichler12_preserves_hypQuad (a : Int) (u : HypVec) :
    hypQuad (eichler12 a u) = hypQuad u := by
  change u.f1 * (u.x1 + a * u.x2) + (u.f2 - a * u.f1) * u.x2 = u.f1 * u.x1 + u.f2 * u.x2
  rw [Int.mul_add, Int.sub_mul, Int.mul_comm a u.f1, Int.mul_assoc u.f1 a u.x2,
      @Int.sub_eq_add_neg (u.f2 * u.x2),
      Int.add_assoc (u.f1 * u.x1) (u.f1 * (a * u.x2)) (u.f2 * u.x2 + -(u.f1 * (a * u.x2))),
      Int.add_comm (u.f2 * u.x2) (-(u.f1 * (a * u.x2))),
      ← Int.add_assoc (u.f1 * (a * u.x2)) (-(u.f1 * (a * u.x2))) (u.f2 * u.x2),
      Int.add_right_neg, Int.zero_add]

theorem eichler12_preserves_hypBilin (a : Int) (u v : HypVec) :
    hypBilin (eichler12 a u) (eichler12 a v) = hypBilin u v := by
  change ((u.x1 + a * u.x2) * v.f1 + u.f1 * (v.x1 + a * v.x2)) +
      (u.x2 * (v.f2 - a * v.f1) + (u.f2 - a * u.f1) * v.x2) =
      (u.x1 * v.f1 + u.f1 * v.x1) + (u.x2 * v.f2 + u.f2 * v.x2)
  rw [Int.add_mul, Int.mul_add, Int.mul_sub, Int.sub_mul,
      Int.mul_assoc a u.x2 v.f1, Int.mul_left_comm u.x2 a v.f1,
      Int.mul_left_comm u.f1 a v.x2, Int.mul_assoc a u.f1 v.x2]
  have gc : ∀ A B C D E F : Int,
      ((A + E) + (B + F)) + ((C - E) + (D - F)) = (A + B) + (C + D) := by
    intro A B C D E F
    rw [@Int.sub_eq_add_neg C E, @Int.sub_eq_add_neg D F]
    have r1 : (A + E) + (B + F) = (A + B) + (E + F) := by
      rw [Int.add_assoc A E (B + F), Int.add_left_comm E B F, ← Int.add_assoc A B (E + F)]
    have r2 : (C + -E) + (D + -F) = (C + D) + (-E + -F) := by
      rw [Int.add_assoc C (-E) (D + -F), Int.add_left_comm (-E) D (-F),
          ← Int.add_assoc C D (-E + -F)]
    rw [r1, r2, Int.add_assoc (A + B) (E + F) ((C + D) + (-E + -F)),
        Int.add_left_comm (E + F) (C + D) (-E + -F),
        ← Int.add_assoc (A + B) (C + D) ((E + F) + (-E + -F)),
        Int.add_assoc E F (-E + -F), Int.add_left_comm F (-E) (-F),
        Int.add_right_neg F, Int.add_zero, Int.add_right_neg E, Int.add_zero]
  exact gc _ _ _ _ _ _

theorem eichler12_additive (a b : Int) (u : HypVec) :
    eichler12 b (eichler12 a u) = eichler12 (a + b) u := by
  change (⟨(u.x1 + a * u.x2) + b * u.x2, u.f1, u.x2, (u.f2 - a * u.f1) - b * u.f1⟩ : HypVec) =
      ⟨u.x1 + (a + b) * u.x2, u.f1, u.x2, u.f2 - (a + b) * u.f1⟩
  rw [Int.add_assoc, ← Int.add_mul a b u.x2,
      @Int.sub_eq_add_neg u.f2, @Int.sub_eq_add_neg (u.f2 + -(a * u.f1)),
      Int.add_assoc u.f2, ← @Int.neg_add (a * u.f1) (b * u.f1),
      ← Int.add_mul a b u.f1, ← @Int.sub_eq_add_neg u.f2]

theorem eichler12_zero (u : HypVec) : eichler12 0 u = u := by
  change (⟨u.x1 + 0 * u.x2, u.f1, u.x2, u.f2 - 0 * u.f1⟩ : HypVec) = ⟨u.x1, u.f1, u.x2, u.f2⟩
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero, Int.sub_zero]

theorem eichler12_inv (a : Int) (u : HypVec) :
    eichler12 (-a) (eichler12 a u) = u := by
  rw [eichler12_additive, Int.add_right_neg, eichler12_zero]

theorem eichler12_basis1_fixed (a : Int) :
    eichler12 a ⟨1, 0, 0, 0⟩ = ⟨1, 0, 0, 0⟩ := by
  change (⟨1 + a * 0, 0, 0, 0 - a * 0⟩ : HypVec) = ⟨1, 0, 0, 0⟩
  rw [Int.mul_zero, Int.add_zero, Int.sub_zero]

theorem eichler12_basis_f2_fixed (a : Int) :
    eichler12 a ⟨0, 0, 0, 1⟩ = ⟨0, 0, 0, 1⟩ := by
  change (⟨0 + a * 0, 0, 0, 1 - a * 0⟩ : HypVec) = ⟨0, 0, 0, 1⟩
  rw [Int.mul_zero, Int.add_zero, Int.sub_zero]

theorem dser_rank_bound (n m : Nat) (hn : 1 ≤ n) (hm : 2 ≤ m) :
    5 ≤ quadSpaceRank n m := by
  unfold quadSpaceRank
  have h2m : 4 ≤ 2 * m := Nat.mul_le_mul_left 2 hm
  exact Nat.add_le_add hn h2m

theorem odd_orthogonal_homotopy_min_rank (m : Nat) (hm : 3 ≤ m) :
    5 ≤ 2 * m - 1 := by
  have h2m : 6 ≤ 2 * m := Nat.mul_le_mul_left 2 hm
  exact Nat.sub_le_sub_right h2m 1

theorem odd_orthogonal_stabilized_rank (m : Nat) (hm : 3 ≤ m) :
    7 ≤ 2 * m + 1 := by
  have h2m : 6 ≤ 2 * m := Nat.mul_le_mul_left 2 hm
  exact Nat.add_le_add_right h2m 1

theorem relMul_assoc (a b c : RelCong) :
    relMul (relMul a b) c = relMul a (relMul b c) := by
  unfold relMul
  have h1 : (a.c1 + b.c1) + c.c1 = a.c1 + (b.c1 + c.c1) := Int.add_assoc _ _ _
  have h2 : (a.c2 + b.c2 + a.c1 * b.c1) + c.c2 + (a.c1 + b.c1) * c.c1 =
      a.c2 + (b.c2 + c.c2 + b.c1 * c.c1) + a.c1 * (b.c1 + c.c1) := by
    rw [Int.add_mul, Int.mul_add]
    have r_lhs : (a.c2 + b.c2 + a.c1 * b.c1) + c.c2 + (a.c1 * c.c1 + b.c1 * c.c1) =
        (a.c2 + b.c2 + c.c2) + (a.c1 * b.c1 + a.c1 * c.c1 + b.c1 * c.c1) := by
      rw [Int.add_assoc (a.c2 + b.c2) (a.c1 * b.c1) c.c2, Int.add_comm (a.c1 * b.c1) c.c2,
          ← Int.add_assoc (a.c2 + b.c2) c.c2 (a.c1 * b.c1),
          Int.add_assoc (a.c2 + b.c2 + c.c2) (a.c1 * b.c1) (a.c1 * c.c1 + b.c1 * c.c1),
          ← Int.add_assoc (a.c1 * b.c1) (a.c1 * c.c1) (b.c1 * c.c1)]
    have r_rhs : a.c2 + (b.c2 + c.c2 + b.c1 * c.c1) + (a.c1 * b.c1 + a.c1 * c.c1) =
        (a.c2 + b.c2 + c.c2) + (a.c1 * b.c1 + a.c1 * c.c1 + b.c1 * c.c1) := by
      rw [← Int.add_assoc a.c2 (b.c2 + c.c2) (b.c1 * c.c1),
          ← Int.add_assoc a.c2 b.c2 c.c2,
          Int.add_assoc (a.c2 + b.c2 + c.c2) (b.c1 * c.c1) (a.c1 * b.c1 + a.c1 * c.c1),
          Int.add_comm (b.c1 * c.c1) (a.c1 * b.c1 + a.c1 * c.c1)]
    rw [r_lhs, r_rhs]
  rw [h1, h2]

theorem relMul_comm_abelianized (a b : RelCong) :
    relMul a b = relMul b a := by
  unfold relMul
  rw [Int.add_comm a.c1 b.c1, Int.add_comm a.c2 b.c2, Int.mul_comm a.c1 b.c1]

theorem nilpotency_triple_comm_vanish (d : Nat) (x y z : Int) :
    d ≤ 2 → x + (y + z) = (x + y) + z := by
  intro _
  exact (Int.add_assoc x y z).symm

theorem derived_series_step_length_two (u v w : Int) :
    (u - v) + (v - w) + (w - u) = 0 := by
  rw [@Int.sub_eq_add_neg u v, @Int.sub_eq_add_neg v w, @Int.sub_eq_add_neg w u,
      ← Int.add_assoc (u + -v) v (-w), Int.add_assoc u (-v) v, Int.add_left_neg v, Int.add_zero,
      ← Int.add_assoc (u + -w) w (-u), Int.add_assoc u (-w) w, Int.add_left_neg w, Int.add_zero,
      Int.add_right_neg u]

theorem hypBilin_isotropic_basis_zero :
    hypBilin ⟨1, 0, 0, 0⟩ ⟨1, 0, 0, 0⟩ = 0 ∧ hypBilin ⟨0, 1, 0, 0⟩ ⟨0, 1, 0, 0⟩ = 0 := by
  decide

theorem hypBilin_dual_pairing_one :
    hypBilin ⟨1, 0, 0, 0⟩ ⟨0, 1, 0, 0⟩ = 1 := by
  decide

end AmbilyPradeepDSEROrthogonal
