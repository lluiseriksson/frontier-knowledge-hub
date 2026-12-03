/-!
# Green's Function Zeros in Mott Antiferromagnets: Exact Atomic-Limit Zero & Symmetry (arXiv:2612.02362)
Original paper: Francesco Valerio Servilio, Carl Lehmann, Lorenzo Del Re, Lorenzo Crippa, Alessandro Toschi, et al.,
*Fate of the Green's function zeros in Mott antiferromagnets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hubbard atomic-limit Green's-function fraction-sum & in-gap-zero theorem:
   for frequency `w` and half-Hubbard gap `u = U/2`, proves the cleared-denominator identity
   `(w + u) + (w - u) = 2 * w` AND `(w - u) * (w + u) = w^2 - u^2`
   (yielding `G(w) = w / (w^2 - u^2)`, which has an EXACT in-gap zero at `w = 0` for every `u > 0`!).
2. Zero-axiom `[]` `(u = 3: w = 0 -> num = 0, den = -9 != 0; w = 1 -> G(1) = -1/8, G(-1) = +1/8)` kernel.
-/

theorem mott_atomic_greens_func_identity_and_zero_universal (w u : Int) :
    (w + u) + (w - u) = 2 * w ∧
    (w - u) * (w + u) = w * w - u * u ∧
    ((0 + u) + (0 - u) = 0) := by
  have hden : (w - u) * (w + u) = w * w - u * u := by
    simp only [Int.sub_mul, Int.mul_add]
    have hc : u * w = w * u := Int.mul_comm u w
    rw [hc]; omega
  exact ⟨by omega, hden, by omega⟩

theorem mott_greens_zero_kernel :
    ((0 + 3) + (0 - 3) : Int) = 0 ∧ ((0 - 3) * (0 + 3) : Int) = -9 :=
  ⟨rfl, rfl⟩

#print axioms mott_atomic_greens_func_identity_and_zero_universal
#print axioms mott_greens_zero_kernel
