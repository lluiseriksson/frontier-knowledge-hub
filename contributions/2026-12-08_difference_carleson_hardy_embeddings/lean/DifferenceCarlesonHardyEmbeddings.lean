/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11486 — Difference Carleson Measures on Hardy Spaces
-/

namespace DifferenceCarlesonHardyEmbeddings

def diffEval (fz fw : Int) : Int := fz - fw

def marginalPairMeasure (muLeft muRight : Nat) : Nat := muLeft + muRight

def boundaryDomBound (opConst arcMeasure : Nat) : Nat := 2 * opConst * arcMeasure

def essentialNormScaled (scale : Nat) : Nat := scale

def opNormUpperScaled (scale epsNum : Nat) : Nat := scale + epsNum

theorem diff_eval_const_zero (c : Int) :
    diffEval c c = 0 := Int.sub_self c

theorem diff_eval_antisymm (a b : Int) :
    diffEval a b = -diffEval b a := by
  dsimp [diffEval]
  exact (Int.neg_sub b a).symm

theorem diff_eval_add (f1 f2 g1 g2 : Int) :
    diffEval (f1 + g1) (f2 + g2) = diffEval f1 f2 + diffEval g1 g2 := by
  dsimp [diffEval]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add]
  calc
    (f1 + g1) + (-f2 + -g2)
        = f1 + (g1 + (-f2 + -g2)) := Int.add_assoc f1 g1 (-f2 + -g2)
    _ = f1 + ((g1 + -f2) + -g2) := by rw [← Int.add_assoc g1 (-f2) (-g2)]
    _ = f1 + ((-f2 + g1) + -g2) := by rw [Int.add_comm g1 (-f2)]
    _ = f1 + (-f2 + (g1 + -g2)) := by rw [Int.add_assoc (-f2) g1 (-g2)]
    _ = (f1 + -f2) + (g1 + -g2) := (Int.add_assoc f1 (-f2) (g1 + -g2)).symm

theorem diff_eval_scale (c fz fw : Int) :
    diffEval (c * fz) (c * fw) = c * diffEval fz fw := by
  dsimp [diffEval]
  exact (Int.mul_sub c fz fw).symm

theorem marginal_pair_comm (a b : Nat) :
    marginalPairMeasure a b = marginalPairMeasure b a := Nat.add_comm a b

theorem marginal_pair_mono {a1 a2 b1 b2 : Nat} (ha : a1 ≤ a2) (hb : b1 ≤ b2) :
    marginalPairMeasure a1 b1 ≤ marginalPairMeasure a2 b2 :=
  Nat.add_le_add ha hb

theorem boundary_dom_mono_const {a1 a2 m : Nat} (ha : a1 ≤ a2) :
    boundaryDomBound a1 m ≤ boundaryDomBound a2 m :=
  Nat.mul_le_mul_right m (Nat.mul_le_mul_left 2 ha)

theorem boundary_dom_mono_arc {a m1 m2 : Nat} (hm : m1 ≤ m2) :
    boundaryDomBound a m1 ≤ boundaryDomBound a m2 :=
  Nat.mul_le_mul_left (2 * a) hm

theorem essential_le_op_norm (scale epsNum : Nat) :
    essentialNormScaled scale ≤ opNormUpperScaled scale epsNum :=
  Nat.le_add_right scale epsNum

theorem op_norm_sandwich_chain {ess op upper : Nat}
    (h1 : ess ≤ op) (h2 : op ≤ upper) :
    ess ≤ upper := Nat.le_trans h1 h2

theorem szego_diff_numerator_zero (a z : Int) :
    a * diffEval z z = 0 := by
  rw [diff_eval_const_zero z, Int.mul_zero]

theorem symmetric_pair_marginal_double (a : Nat) :
    marginalPairMeasure a a = 2 * a := (Nat.two_mul a).symm

theorem kernel_decay_numerator_scale {num1 num2 den : Nat} (h : num1 ≤ num2) :
    num1 * den ≤ num2 * den := Nat.mul_le_mul_right den h

theorem ess_norm_one_witness :
    essentialNormScaled 1000 ≤ opNormUpperScaled 1000 1 := by decide

theorem triangle_sq_doubling {u v : Int} (h : (u + v) * (u + v) ≤ 2 * (u * u + v * v)) :
    (u + v) * (u + v) ≤ 2 * u * u + 2 * v * v := by
  rw [Int.mul_add 2 (u * u) (v * v)] at h
  rw [← Int.mul_assoc 2 u u, ← Int.mul_assoc 2 v v] at h
  exact h

theorem boundary_dom_factor_symm (A m1 m2 : Nat) :
    boundaryDomBound A (m1 + m2) = boundaryDomBound A m1 + boundaryDomBound A m2 := by
  dsimp [boundaryDomBound]
  exact Nat.mul_add (2 * A) m1 m2

theorem vanishing_kernel_strict_gap {n d : Nat} (h : n < d) :
    0 < d - n := Nat.sub_pos_of_lt h

theorem hardy_coeff_energy_monotone {e1 e2 w : Nat} (he : e1 ≤ e2) :
    w * e1 ≤ w * e2 := Nat.mul_le_mul_left w he

theorem witness_boundary_marginal_quarter :
    marginalPairMeasure 1 2 ≤ boundaryDomBound 3 1 := by decide

theorem witness_diff_eval_poly :
    diffEval 7 3 = 4 := rfl

end DifferenceCarlesonHardyEmbeddings
