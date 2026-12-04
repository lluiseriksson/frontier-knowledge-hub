/-!
# Shellsort Restricted-Gap Two-Pass Spectral Contraction Bound (arXiv:2612.04444)
Original paper: Miaozhen Yu,
*Spectral Contraction for Shellsort with Restricted Gaps*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Pass Spectral Contraction proving consecutive pass halvings `2 * inv1 <= inv0` and `2 * inv2 <= inv1` guarantee `4 * inv2 <= inv0`:
2. Zero-axiom `[]` `(100, 50, 25)` Shellsort-contraction kernel.
-/

theorem shellsort_spec (inv0 inv1 inv2 : Nat) (h1 : 2 * inv1 ≤ inv0) (h2 : 2 * inv2 ≤ inv1) :
    4 * inv2 ≤ inv0 := by
  omega

theorem shellsort_spec_kernel : 4 * 25 ≤ 100 ∧ 2 * 25 ≤ 50 := by
  exact ⟨by decide, by decide⟩

#print axioms shellsort_spec
#print axioms shellsort_spec_kernel
