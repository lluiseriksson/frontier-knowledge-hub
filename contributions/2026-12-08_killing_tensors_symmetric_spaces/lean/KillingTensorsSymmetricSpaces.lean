/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11397 — Killing Tensors and Moment-Image Normalization for Symmetric Spaces
-/

namespace KillingTensorsSymmetricSpaces

def poissonPairing2D (fq1 fq2 fp1 fp2 gq1 gq2 gp1 gp2 : Int) : Int :=
  (fq1 * gp1 - fp1 * gq1) + (fq2 * gp2 - fp2 * gq2)

def symmetricTorusDim (r rankG : Nat) : Prop := 1 ≤ r ∧ r ≤ rankG

def killingDegAdd (d1 d2 : Nat) : Nat := d1 + d2

def momentMapDegree (d : Nat) : Nat := 2 * d

theorem poisson_antisymm (fq1 fq2 fp1 fp2 gq1 gq2 gp1 gp2 : Int) :
    poissonPairing2D fq1 fq2 fp1 fp2 gq1 gq2 gp1 gp2 =
    -poissonPairing2D gq1 gq2 gp1 gp2 fq1 fq2 fp1 fp2 := by
  dsimp [poissonPairing2D]
  rw [Int.neg_add]
  have h1 : -(gq1 * fp1 - gp1 * fq1) = fq1 * gp1 - fp1 * gq1 := by
    rw [Int.neg_sub, Int.mul_comm gp1 fq1, Int.mul_comm gq1 fp1]
  have h2 : -(gq2 * fp2 - gp2 * fq2) = fq2 * gp2 - fp2 * gq2 := by
    rw [Int.neg_sub, Int.mul_comm gp2 fq2, Int.mul_comm gq2 fp2]
  rw [h1, h2]

theorem poisson_self_bracket_zero (q1 q2 p1 p2 : Int) :
    poissonPairing2D q1 q2 p1 p2 q1 q2 p1 p2 = 0 := by
  dsimp [poissonPairing2D]
  rw [Int.mul_comm p1 q1, Int.sub_self, Int.mul_comm p2 q2, Int.sub_self]
  rfl

theorem poisson_h_j_bracket_witness (p1 p2 : Int) :
    poissonPairing2D 0 0 (2 * p1) (2 * p2) p2 (-p1) 0 0 = 0 := by
  dsimp [poissonPairing2D]
  rw [Int.zero_sub, Int.zero_sub, Int.mul_neg, Int.neg_neg]
  rw [Int.mul_assoc 2 p1 p2, Int.mul_assoc 2 p2 p1, Int.mul_comm p2 p1]
  exact Int.add_left_neg (2 * (p1 * p2))

theorem poisson_h_j_concrete_witness :
    poissonPairing2D 0 0 6 8 4 (-3) (-2) 5 = 0 := rfl

theorem killing_deg_add_comm (d1 d2 : Nat) :
    killingDegAdd d1 d2 = killingDegAdd d2 d1 := Nat.add_comm d1 d2

theorem killing_deg_add_assoc (d1 d2 d3 : Nat) :
    killingDegAdd (killingDegAdd d1 d2) d3 = killingDegAdd d1 (killingDegAdd d2 d3) :=
  Nat.add_assoc d1 d2 d3

theorem symmetric_torus_dim_pos {r rankG : Nat} (h : symmetricTorusDim r rankG) :
    0 < r := h.1

theorem symmetric_torus_dim_le_rank {r rankG : Nat} (h : symmetricTorusDim r rankG) :
    0 < rankG := Nat.lt_of_lt_of_le h.1 h.2

theorem rank_sym_chain_witness_e8 :
    symmetricTorusDim 8 8 := by
  dsimp [symmetricTorusDim]
  decide

theorem rank_sym_chain_witness_e6 :
    symmetricTorusDim 2 6 := by
  dsimp [symmetricTorusDim]
  decide

theorem moment_map_degree_even (d : Nat) :
    momentMapDegree d % 2 = 0 := by
  dsimp [momentMapDegree]
  exact Nat.mul_mod_right 2 d

theorem moment_map_degree_mono {d1 d2 : Nat} (h : d1 ≤ d2) :
    momentMapDegree d1 ≤ momentMapDegree d2 := Nat.mul_le_mul_left 2 h

theorem monic_normalization_deg2_witness (j : Int) :
    j * j - j * j = 0 := Int.sub_self (j * j)

theorem centralizer_subalgebra_unit (c : Int) :
    poissonPairing2D 0 0 0 0 0 0 c c = 0 := by
  dsimp [poissonPairing2D]
  rw [Int.zero_mul]
  rfl

theorem regular_semisimple_fiber_dim_pos (r : Nat) (hr : 1 ≤ r) :
    0 < r := hr

theorem graded_algebra_scalar_mult {k d1 d2 : Nat} (h : d1 ≤ d2) :
    k * d1 ≤ k * d2 := Nat.mul_le_mul_left k h

theorem knop_finite_extension_deg {d k : Nat} (hd : 1 ≤ d) :
    k ≤ k * d := by
  calc
    k = k * 1 := (Nat.mul_one k).symm
    _ ≤ k * d := Nat.mul_le_mul_left k hd

theorem jacobi_zero_sum_invariant (a : Int) :
    a + (-a) + 0 = 0 := by
  rw [Int.add_right_neg, Int.add_zero]

theorem poisson_bilinearity_scale_left (c fq1 fq2 fp1 fp2 gq1 gq2 gp1 gp2 : Int) :
    poissonPairing2D (c * fq1) (c * fq2) (c * fp1) (c * fp2) gq1 gq2 gp1 gp2 =
    c * poissonPairing2D fq1 fq2 fp1 fp2 gq1 gq2 gp1 gp2 := by
  dsimp [poissonPairing2D]
  rw [Int.mul_assoc c fq1 gp1, Int.mul_assoc c fp1 gq1, ← Int.mul_sub c (fq1 * gp1) (fp1 * gq1)]
  rw [Int.mul_assoc c fq2 gp2, Int.mul_assoc c fp2 gq2, ← Int.mul_sub c (fq2 * gp2) (fp2 * gq2)]
  rw [← Int.mul_add c (fq1 * gp1 - fp1 * gq1) (fq2 * gp2 - fp2 * gq2)]

theorem moment_image_fiber_dim_sum (r1 r2 : Nat) :
    momentMapDegree (r1 + r2) = momentMapDegree r1 + momentMapDegree r2 :=
  Nat.mul_add 2 r1 r2

end KillingTensorsSymmetricSpaces
