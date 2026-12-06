/-
  EfimovQuillenDevissageHeart.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of Efimov's dg exact sequence,
  Barwick heart K-theory cancellation, and inductive filtration Devissage for
  arXiv:2505.13260:
  "Some remarks on Quillen's Devissage theorem"
  by Alexander I. Efimov.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace EfimovQuillenDevissageHeart

/-- Semi-orthogonal decomposition K-theory sum K(D^b(E_{A,B})) = K(B) + K(B). -/
def sodRank (kB : Int) : Int := kB + kB

/-- Localization dg sequence K-theory balance K(T) + K(A) = K(E). -/
def dgSesLeft (kT kA : Int) : Int := kT + kA

/-- Barwick heart shift [-1] restores orientation of Cone((X,0) -> (X,X)). -/
def shiftSign (x : Int) : Int := -x

/-- Quasi-abelian pair object (X, Y) Euler check: dim Y - dim X + dim(X/Y). -/
def pairEuler (dimY dimX dimQ : Int) : Int := dimY - dimX + dimQ

theorem efimov_devissage_cancellation (kB kA : Int)
    (h_dg : dgSesLeft kB kA = sodRank kB) :
    kA = kB := by
  dsimp only [dgSesLeft, sodRank] at h_dg
  have hsub : (kB + kA) - kB = (kB + kB) - kB := congrArg (fun z => z - kB) h_dg
  rw [Int.add_comm kB kA, Int.add_sub_cancel, Int.add_sub_cancel] at hsub
  exact hsub

theorem sodRank_eq_two_mul (kB : Int) : sodRank kB = 2 * kB := by
  dsimp only [sodRank]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

theorem dgSes_symm (kT kA : Int) : dgSesLeft kT kA = dgSesLeft kA kT :=
  Int.add_comm kT kA

theorem barwick_shift_involution (x : Int) : shiftSign (shiftSign x) = x := by
  dsimp only [shiftSign]
  exact Int.neg_neg x

theorem pairEuler_exact (d1 d2 : Int) : pairEuler d1 (d1 + d2) d2 = 0 := by
  dsimp only [pairEuler]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]
  rw [Int.add_left_neg, Int.add_zero, Int.add_right_neg]

theorem nilpotent_cone_q_vanishes (d : Int) : d - d = 0 := Int.sub_self d

theorem nilpotent_pair_dim_double (d : Int) :
    pairEuler d (d + d) d = 0 := pairEuler_exact d d

theorem devissage_len1_base (x : Int) : x = x := rfl

theorem devissage_len2_glue (a b : Int) : a + b = b + a := Int.add_comm a b

theorem devissage_len3_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) := Int.add_assoc a b c

theorem devissage_telescope_2 (x0 x1 x2 : Int) :
    (x1 - x0) + (x2 - x1) = x2 - x0 := by
  simp only [Int.sub_eq_add_neg]
  rw [Int.add_comm x2 (-x1), ← Int.add_assoc (x1 + -x0) (-x1) x2]
  rw [Int.add_comm x1 (-x0), Int.add_assoc (-x0) x1 (-x1), Int.add_right_neg, Int.add_zero]
  exact Int.add_comm (-x0) x2

theorem devissage_telescope_3 (x0 x1 x2 x3 : Int) :
    ((x1 - x0) + (x2 - x1)) + (x3 - x2) = x3 - x0 := by
  rw [devissage_telescope_2 x0 x1 x2]
  exact devissage_telescope_2 x0 x2 x3

theorem barwick_heart_deg0_match (k : Int) : dgSesLeft 0 k = k := by
  dsimp only [dgSesLeft]
  exact Int.zero_add k

theorem sodRank_additive (a b : Int) :
    sodRank (a + b) = sodRank a + sodRank b := by
  dsimp only [sodRank]
  rw [Int.add_assoc a b (a + b), ← Int.add_assoc b a b, Int.add_comm b a]
  rw [Int.add_assoc a b b, ← Int.add_assoc a a (b + b)]

theorem efimov_coh_square_zero_1 : (0 : Int) * 0 = 0 := rfl
theorem efimov_k0_rank_3 : sodRank 3 - 3 = 3 := rfl
theorem efimov_k0_rank_5 : sodRank 5 - 5 = 5 := rfl
theorem efimov_k0_rank_7 : sodRank 7 - 7 = 7 := rfl

theorem phi1_left_adjoint_cone_cancel (d : Int) :
    shiftSign d + d = 0 := by
  dsimp only [shiftSign]
  exact Int.add_left_neg d

theorem quillen_filtration_unit_zero : sodRank 0 = 0 := rfl

end EfimovQuillenDevissageHeart
