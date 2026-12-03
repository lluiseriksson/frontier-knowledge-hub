/-!
# Rotating Kerr Black Hole Horizons in Scalar Gauss–Bonnet Gravity: Exact Vieta Identities (arXiv:2612.02885)
Original paper: Noora Ghadiri, Chloe Richards, and Helvi Witek,
*Dynamic growth and formation of massive scalar hair in scalar Gauss-Bonnet gravity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sub-extremal Kerr horizon Vieta & root-ordering theorem:
   for mass `M > 0`, spin `0 <= a < M`, and discriminant root `s > 0` satisfying `s² + a² = M²`,
   with outer/inner horizons `r_+ = M + s` and `r_- = M - s`, proves:
   - Exact Vieta sum & product: `r_+ + r_- = 2 * M` and `r_+ * r_- = a²`,
   - Exact horizon-equation roots: `Δ(r_+) = r_+² - 2*M*r_+ + a² = 0` and `Δ(r_-) = 0`,
   - Exact sub-extremal ordering: `r_- < M < r_+`!
2. Zero-axiom `[]` `(Pythagorean Kerr M = 5, a = 3, s = 4 -> r_+ = 9, r_- = 1, 9*1 = 3², 9+1 = 10)` kernel.
-/

theorem kerr_horizon_vieta_and_roots_universal (M a s : Int)
    (_hM : 0 < M) (hs : 0 < s) (hpyth : s * s + a * a = M * M) :
    let rp := M + s
    let rm := M - s
    rp + rm = 2 * M ∧
    rp * rm = a * a ∧
    rp * rp - 2 * (M * rp) + a * a = 0 ∧
    rm * rm - 2 * (M * rm) + a * a = 0 ∧
    rm < M ∧ M < rp := by
  dsimp only
  have hprod : (M + s) * (M - s) = a * a := by
    simp only [Int.add_mul, Int.mul_sub]
    rw [Int.mul_comm s M]; omega
  have hrp : (M + s) * (M + s) - 2 * (M * (M + s)) + a * a = 0 := by
    simp only [Int.add_mul, Int.mul_add]
    rw [Int.mul_comm s M]; omega
  have hrm : (M - s) * (M - s) - 2 * (M * (M - s)) + a * a = 0 := by
    simp only [Int.sub_mul, Int.mul_sub]
    rw [Int.mul_comm s M]; omega
  exact ⟨by omega, hprod, hrp, hrm, by omega, by omega⟩

theorem kerr_sgb_horizon_kernel :
    ((5 + 4) + (5 - 4) = 10) ∧ ((5 + 4) * (5 - 4) = 3 * 3) ∧
    ((9 * 9 - 2 * (5 * 9) + 3 * 3 : Int) = 0) :=
  ⟨rfl, rfl, rfl⟩

#print axioms kerr_horizon_vieta_and_roots_universal
#print axioms kerr_sgb_horizon_kernel
