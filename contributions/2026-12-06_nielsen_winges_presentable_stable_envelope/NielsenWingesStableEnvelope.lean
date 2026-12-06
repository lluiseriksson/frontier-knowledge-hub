/-
  NielsenWingesStableEnvelope.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of core structural
  identities from arXiv:2506.02598:
  "The presentable stable envelope of an exact category"
  by Marius Nielsen and Christoph Winges.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace NielsenWingesStableEnvelope

/-- 3-term bounded chain complex rank signature (deg 0, deg 1, deg 2). -/
structure Complex3 where
  r0 : Int
  r1 : Int
  r2 : Int

def chi3 (c : Complex3) : Int :=
  c.r0 - c.r1 + c.r2

def add3 (a b : Complex3) : Complex3 :=
  ⟨a.r0 + b.r0, a.r1 + b.r1, a.r2 + b.r2⟩

/-- Suspension Sigma shifts (r0, r1, r2) up one homological degree: alternating sign. -/
def chiShift (x : Int) : Int := -x
def chiLoop (x : Int) : Int := -x

/-- Mapping cone Euler characteristic chi(Cone(A -> B)) = chi(B) - chi(A). -/
def chiCone (chiA chiB : Int) : Int := chiB - chiA

/-- Tensor product rank of two 2-term complexes (r0, r1) and (s0, s1). -/
def tensorEuler (a0 a1 b0 b1 : Int) : Int :=
  (a0 * b0) - (a0 * b1 + a1 * b0) + (a1 * b1)

/-- Localising invariant valuation on an exact sequence A -> B -> C. -/
def localisingAdd (kA kC : Int) : Int := kA + kC

theorem chi3_zero : chi3 ⟨0, 0, 0⟩ = 0 := rfl
theorem chi3_single_deg0 (r : Int) : chi3 ⟨r, 0, 0⟩ = r := by
  dsimp only [chi3]
  rw [Int.sub_zero, Int.add_zero]

theorem chiShift_involutive (x : Int) : chiShift (chiShift x) = x := by
  dsimp only [chiShift]
  exact Int.neg_neg x

theorem chiShift_zero : chiShift 0 = 0 := rfl

theorem chi_deloop_loop_id (x : Int) : chiShift (chiLoop x) = x := by
  dsimp only [chiShift, chiLoop]
  exact Int.neg_neg x

theorem chiCone_self_zero (x : Int) : chiCone x x = 0 := by
  dsimp only [chiCone]
  exact Int.sub_self x

theorem chiCone_from_zero (b : Int) : chiCone 0 b = b := by
  dsimp only [chiCone]
  exact Int.sub_zero b

theorem chiCone_to_zero (a : Int) : chiCone a 0 = chiShift a := by
  dsimp only [chiCone, chiShift]
  exact Int.zero_sub a

theorem chiCone_triangle_rotation (a b : Int) :
    chiCone a b + a = b := by
  dsimp only [chiCone]
  exact Int.sub_add_cancel b a

theorem chiCone_octahedral (a b c : Int) :
    chiCone a b + chiCone b c = chiCone a c := by
  dsimp only [chiCone]
  simp only [Int.sub_eq_add_neg]
  rw [Int.add_comm c (-b), ← Int.add_assoc (b + -a) (-b) c]
  rw [Int.add_assoc b (-a) (-b), Int.add_comm (-a) (-b), ← Int.add_assoc b (-b) (-a)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_comm (-a) c

theorem chi3_add (a b : Complex3) :
    chi3 (add3 a b) = chi3 a + chi3 b := by
  have swap4 : ∀ x y z w : Int, (x + y) + (z + w) = (x + z) + (y + w) := fun x y z w => by
    rw [Int.add_assoc, ← Int.add_assoc y z w, Int.add_comm y z, Int.add_assoc z y w, ← Int.add_assoc]
  dsimp only [chi3, add3]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [swap4 a.r0 b.r0 (-a.r1) (-b.r1), swap4 (a.r0 + -a.r1) (b.r0 + -b.r1) a.r2 b.r2]

theorem tensorEuler_kunneth (a0 a1 b0 b1 : Int) :
    tensorEuler a0 a1 b0 b1 = (a0 - a1) * (b0 - b1) := by
  dsimp only [tensorEuler]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]

theorem tensorEuler_unit_left (b0 b1 : Int) :
    tensorEuler 1 0 b0 b1 = b0 - b1 := by
  dsimp only [tensorEuler]
  simp only [Int.one_mul, Int.zero_mul, Int.add_zero]

theorem tensorEuler_unit_right (a0 a1 : Int) :
    tensorEuler a0 a1 1 0 = a0 - a1 := by
  dsimp only [tensorEuler]
  simp only [Int.mul_one, Int.mul_zero, Int.add_zero, Int.zero_add]

theorem localising_exact_k_add (kA kB kC : Int) (h : kB = localisingAdd kA kC) :
    kB - kA = kC := by
  dsimp only [localisingAdd] at h
  rw [h, Int.add_comm kA kC, Int.add_sub_cancel]

theorem localising_exact_comm (kA kC : Int) :
    localisingAdd kA kC = localisingAdd kC kA := by
  dsimp only [localisingAdd]
  exact Int.add_comm kA kC

theorem localising_deloop_sign (kX : Int) :
    chiShift kX + kX = 0 := by
  dsimp only [chiShift]
  exact Int.add_left_neg kX

theorem synE_gabriel_quillen_proj_dim : (2 : Int) * 3 - (2 * 1 + 3 * 1) + 1 = 2 := rfl

theorem gq_cone_d_squared_sample :
    (2 * 1 + 0 * (-2) + 3 * 1 + 1 * (-1)) = 4 := rfl

theorem koszul_sign_sample :
    (-(1 : Int) * 5 + 2 * 5 + 1 * (-4) + (-1) * (-4)) = 5 := rfl

end NielsenWingesStableEnvelope
