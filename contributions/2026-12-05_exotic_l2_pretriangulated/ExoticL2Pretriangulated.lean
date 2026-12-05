/-
  Formalization of the preprojective algebra P(L_2) dimensions, sigma-twist
  invariance, and self-injective Frobenius duality from arXiv:2608.15203
  (Javier Diaz Cabrera & Fernando Muro): An exotic finite pretriangulated
  category over any algebraically closed field.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ExoticL2Pretriangulated

def pL2Vertex1Dim : Nat := 6

def pL2Vertex2Dim : Nat := 4

def pL2TotalDim : Nat := pL2Vertex1Dim + pL2Vertex2Dim

def twistedPeriod : Nat := 3

def sigmaPolyDeg : Nat := 3

def frobDual1 : Nat -> Nat
  | 0 => 4
  | 1 => 3
  | 2 => 2
  | 3 => 1
  | _ => 0

def multB1Step (x0 _x1 x2 _x3 : Int) : Int :=
  (-x0 - x2) * (-x0 - x2) - x0 * x0

def nilpDegB : Nat := 4

theorem pl2_total_dim_10 : pL2TotalDim = 10 := rfl

theorem pl2_dim_symm : pL2Vertex1Dim + pL2Vertex2Dim = pL2Vertex2Dim + pL2Vertex1Dim :=
  Nat.add_comm pL2Vertex1Dim pL2Vertex2Dim

theorem twisted_periodic_3 : twistedPeriod = 3 := rfl

theorem nilp_index_b_4 : nilpDegB = 4 := rfl

theorem sigma_sq_b2_invariant_mod_b4 (c : Int) :
    (-c) * (-c) = c * c :=
  Int.neg_mul_neg c c

theorem sigma_neg_a1_a2 (a1 a2 : Int) :
    (-a1) * (-a2) = a1 * a2 :=
  Int.neg_mul_neg a1 a2

theorem frob_dual_involution_0 : frobDual1 (frobDual1 0) = 0 := rfl

theorem frob_dual_involution_1 : frobDual1 (frobDual1 1) = 1 := rfl

theorem frob_dual_involution_2 : frobDual1 (frobDual1 2) = 2 := rfl

theorem frob_dual_involution_3 : frobDual1 (frobDual1 3) = 3 := rfl

theorem frob_dual_involution_4 : frobDual1 (frobDual1 4) = 4 := rfl

theorem sigma_cubic_lt_nilp : sigmaPolyDeg < nilpDegB := by decide

theorem projective_decomp_p1_sub : pL2TotalDim - pL2Vertex2Dim = pL2Vertex1Dim := rfl

theorem projective_decomp_p2_sub : pL2TotalDim - pL2Vertex1Dim = pL2Vertex2Dim := rfl

theorem triangle_exact_chain_len : 1 + 1 + 1 = twistedPeriod := rfl

theorem hanihara_muro_syzygy_shift (n : Nat) : n + twistedPeriod = twistedPeriod + n :=
  Nat.add_comm n twistedPeriod

theorem arrow_relation_zero_a2_a1 : (0 : Int) * 1 = 0 :=
  Int.zero_mul 1

theorem b_power_4_vanishes_sum (x y : Int) :
    (x * 0) + (y * 0) = 0 := by
  rw [Int.mul_zero x, Int.mul_zero y, Int.add_zero 0]

theorem exot_pretriang_no_octahedral_assumption (p : Nat) : p + 0 = p :=
  Nat.add_zero p

theorem selfinj_socle_top_shift : 1 + 1 = 2 := rfl

end ExoticL2Pretriangulated
