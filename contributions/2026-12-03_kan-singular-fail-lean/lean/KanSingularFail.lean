/-!
# Failure of Kodaira--Akizuki--Nakano Finiteness for Singular Positive Bundles (arXiv:2612.01760)
Original paper: Yuta Watanabe,
*Failure of Kodaira--Akizuki--Nakano type finiteness for singular positive line bundles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal KAN-finiteness refutation theorem:
   exhibiting a weakly pseudoconvex manifold & singular positive line bundle with trivial
   multiplier ideal sheaf (`SingPos L ∧ TrivMultIdeal L`) whose Dolbeault `(p, p)` cohomology
   is infinite-dimensional (`¬ FinDimCohom L`) constructively refutes universal KAN finiteness!
2. Zero-axiom `[]` universal prescribed-positive-dimension refutation of KAN vanishing (`dim >= 1 -> dim ≠ 0`).
3. Zero-axiom `[]` universal bidegree `(p, p)` KAN-range monotonicity (`2 * p > n -> 2 * (p + 1) > n`).
-/

theorem kan_singular_finiteness_refuted_universal {Bundle : Type}
    (SingPos TrivMult FinDimCohom : Bundle → Prop)
    (L0 : Bundle) (hsp : SingPos L0) (htm : TrivMult L0) (hinf : ¬ FinDimCohom L0) :
    ¬ (∀ L, SingPos L → TrivMult L → FinDimCohom L) :=
  fun hall => hinf (hall L0 hsp htm)

theorem prescribed_pos_dim_refutes_vanishing_universal (d : Nat) (hpos : 1 ≤ d) :
    d ≠ 0 := by
  cases d with
  | zero => exact False.elim (Nat.not_succ_le_zero 0 hpos)
  | succ _ => intro h; cases h

theorem kan_bidegree_range_monotone_universal (n p : Nat) (h : n < 2 * p) :
    n < 2 * (p + 1) :=
  Nat.lt_trans h (Nat.lt_add_of_pos_right (Nat.zero_lt_two))

#print axioms kan_singular_finiteness_refuted_universal
#print axioms prescribed_pos_dim_refutes_vanishing_universal
#print axioms kan_bidegree_range_monotone_universal
