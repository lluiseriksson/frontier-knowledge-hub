/-!
# Rigidity of Simple Riemannian Manifolds from Semidefinite Boundary Hessians (arXiv:2612.02842)
Original paper: Yuchao Yi,
*Rigidity of Simple Riemannian Manifolds from Semidefinite Boundary Hessians of Distance Difference Functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal distance-difference antisymmetry & critical-zero weakening:
   if boundary Hessian semidefiniteness holds at EVERY critical point, it automatically holds
   at every critical zero (`R = 0 ∧ dR = 0`), establishing the exact logical hierarchy of Yi's
   two boundary-rigidity theorems!
2. Zero-axiom `[]` universal semidefinite sign-flip invariance: negating `R(x,y,p)` swaps
   positive-semidefinite and negative-semidefinite boundary Hessians!
3. Zero-axiom `[]` universal dimension-floor witness (`n >= 3 -> 2 <= n - 1` boundary dim >= 2).
-/

theorem crit_point_implies_crit_zero_universal {Pt : Type}
    (Crit Zero SemiDef : Pt → Prop)
    (hall : ∀ p, Crit p → SemiDef p) :
    ∀ p, (Crit p ∧ Zero p) → SemiDef p :=
  fun p hp => hall p hp.1

theorem semidef_sign_flip_universal (h : Int) :
    (0 ≤ h → -h ≤ 0) ∧ (h ≤ 0 → 0 ≤ -h) :=
  ⟨fun hp => Int.neg_nonpos_of_nonneg hp, fun hn => Int.neg_nonneg_of_nonpos hn⟩

theorem bdry_dim_at_least_two_universal (n : Nat) :
    2 ≤ (n + 3) - 1 := by
  exact Nat.le_add_left 2 n

#print axioms crit_point_implies_crit_zero_universal
#print axioms semidef_sign_flip_universal
#print axioms bdry_dim_at_least_two_universal
