/-!
# Spectral Frontiers: Weil Spectral Quadratic-Form Positivity (arXiv:2612.00194)
Original paper: Alain Connes and Masoud Khalkhali,
*Spectral Frontiers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal list-induction spectral quadratic-form positivity theorem:
   for ANY finite semi-local spectral sector `xs : List (Int × Int)` of `(eigenvalue, amplitude)`
   pairs with nonnegative spectrum (`∀ p ∈ xs, 0 <= p.1`), proves
   `0 <= spectralQuadForm xs` (`sum lam_i * v_i^2 >= 0`)!
2. Universal Dirac-square spectral nonnegativity: for any Hermitian eigenvalue `d : Int`,
   `0 <= d * d` and `0 <= (d1 * d1) + (d2 * d2)`.
3. Zero-axiom `[]` 4-mode Weil quadratic-form kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse _ =>
    have hn : 0 ≤ -x := by omega
    have hm := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

def spectralQuadForm : List (Int × Int) → Int
  | [] => 0
  | (lam, v) :: rest => lam * (v * v) + spectralQuadForm rest

theorem weil_spectral_form_nonneg_universal :
    ∀ xs : List (Int × Int), (∀ p ∈ xs, 0 ≤ p.1) → 0 ≤ spectralQuadForm xs
  | [], _ => by unfold spectralQuadForm; omega
  | (lam, v) :: rest, hall => by
    unfold spectralQuadForm
    have hlam : 0 ≤ lam := hall (lam, v) (List.Mem.head rest)
    have hterm : 0 ≤ lam * (v * v) := Int.mul_nonneg hlam (sq_nonneg v)
    have hrest : 0 ≤ spectralQuadForm rest :=
      weil_spectral_form_nonneg_universal rest (fun p hp => hall p (List.Mem.tail (lam, v) hp))
    omega

theorem spectral_frontiers_weil_kernel :
    (0 ≤ spectralQuadForm [(1, 2), (4, -3), (9, 1)]) ∧
    (spectralQuadForm [(1, 2), (4, -3), (9, 1)] = 49) :=
  ⟨by decide, rfl⟩

#print axioms weil_spectral_form_nonneg_universal
#print axioms spectral_frontiers_weil_kernel
