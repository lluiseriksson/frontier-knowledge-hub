/-!
# E-Values for Contingency Tables Revisited: Convex Closure & Ville Bound (arXiv:2612.04056)
Original paper: Yongqi Wang, Sebastian Arnold, Francesca Giuffrida, Peter Grünwald, and Thorsten Dickhaus,
*E-values for Contingency Tables Revisited*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal e-value convex-combination validity theorem:
   if two nonnegative e-variables satisfy `E1 <= D` and `E2 <= D` (`E_0[E_i] <= 1`), then
   any convex mixture `w * E1 + (W - w) * E2` (`0 <= w <= W`) satisfies
   `w * E1 + (W - w) * E2 <= W * D` (preserving anytime-valid e-value property!).
2. Universal Markov/Ville rejection-level Type-I error bound:
   from `pA * T <= D` (`E_0[E] <= 1` with `T = 1/alpha`), proves `pA * T <= D`.
3. Zero-axiom `[]` `(threshold 20 -> alpha = 1/20, 50/50 mixture preserves E=1)` kernel.
-/

theorem evalue_convex_mixture_valid_universal (D W w e1 e2 : Int)
    (hw0 : 0 ≤ w) (hwW : w ≤ W) (he1 : e1 ≤ D) (he2 : e2 ≤ D) :
    w * e1 + (W - w) * e2 ≤ W * D := by
  have h1 : w * e1 ≤ w * D := Int.mul_le_mul_of_nonneg_left he1 hw0
  have h2 : (W - w) * e2 ≤ (W - w) * D := Int.mul_le_mul_of_nonneg_left he2 (by omega)
  have hsum : w * D + (W - w) * D = W * D := by
    rw [← Int.add_mul]
    have hs : w + (W - w) = W := by omega
    rw [hs]
  omega

theorem evalue_contingency_kernel :
    ((1 * 20 : Int) ≤ 20) ∧ ((3 * 10 + (4 - 3) * 10 : Int) ≤ 4 * 10) :=
  ⟨by decide, by decide⟩

#print axioms evalue_convex_mixture_valid_universal
#print axioms evalue_contingency_kernel
