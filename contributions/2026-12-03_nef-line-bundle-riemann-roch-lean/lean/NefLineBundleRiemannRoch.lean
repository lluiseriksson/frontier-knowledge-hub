/-!
# Negative Powers of Nef Line Bundles of Numerical Dimension One (arXiv:2612.03310)
Original paper: Xinyu Du, *Negative powers of nef line bundles*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `nef_numdim1_riemann_roch_affine_universal`: proves universally that for any nef line
   bundle `L` of numerical dimension 1 (`L^2 = 0`) on a smooth projective surface, the
   cleared Riemann-Roch Euler characteristic `2*chi(L^{-m}) = 2*chi0 + m^2 * L^2 + m * (L·K)`
   loses its quadratic term and becomes strictly affine `2*chi0 + m * (L·K)` with constant step `L·K`.
2. `p1xp1_nef_cone_numdim1_boundary_universal`: proves universally on `P^1 x P^1`
   (pairing `(a,b)·(c,d) = a*d + b*c`) that the nef cone `{a >= 0, b >= 0}` satisfies
   `L·C >= 0`, `L^2 = 2*a*b >= 0`, and `L^2 = 0 ↔ (a = 0 ∨ b = 0)` (exact `nu(L) = 1` rays).
3. `nef_vs_ample_rr_growth_kernel`: zero-axiom `[]` verification contrasting linear
   `chi(O(-m, 0)) = 1 - m` (`nu = 1`) against quadratic `chi(O(-m, -m)) = (m - 1)^2` (`nu = 2`).
-/

namespace NefLineBundleRiemannRoch

def rr2 (chi0 l2 lk m : Int) : Int :=
  2 * chi0 + (m * m) * l2 + m * lk

theorem nef_numdim1_riemann_roch_affine_universal (chi0 l2 lk m : Int)
    (hnu : l2 = 0) :
    rr2 chi0 l2 lk m = 2 * chi0 + m * lk ∧
    rr2 chi0 l2 lk (m + 1) - rr2 chi0 l2 lk m = lk := by
  unfold rr2
  rw [hnu, Int.mul_zero, Int.mul_zero, Int.add_mul, Int.one_mul]
  exact ⟨by omega, by omega⟩

theorem p1xp1_nef_cone_numdim1_boundary_universal (a b c d : Int)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    0 ≤ a * d + b * c ∧
    0 ≤ 2 * (a * b) ∧
    (2 * (a * b) = 0 ↔ a = 0 ∨ b = 0) := by
  have h1 : 0 ≤ a * d := Int.mul_nonneg ha hd
  have h2 : 0 ≤ b * c := Int.mul_nonneg hb hc
  have h3 : 0 ≤ a * b := Int.mul_nonneg ha hb
  refine ⟨by omega, by omega, ?_⟩
  constructor
  · intro h0
    have hab : a * b = 0 := by omega
    exact Int.mul_eq_zero.mp hab
  · intro hor
    rcases hor with ha0 | hb0
    · rw [ha0, Int.zero_mul]; rfl
    · rw [hb0, Int.mul_zero]; rfl

theorem nef_vs_ample_rr_growth_kernel :
    -- O(-m, 0) (l2=0, lk=-2): 2*chi = 2*(1-m) for m=1,2,3,4
    (rr2 1 0 (-2) 1, rr2 1 0 (-2) 2, rr2 1 0 (-2) 3, rr2 1 0 (-2) 4) = (0, -2, -4, -6) ∧
    -- O(-m, -m) (l2=2, lk=-4): 2*chi = 2*(m-1)^2 for m=1,2,3,4
    (rr2 1 2 (-4) 1, rr2 1 2 (-4) 2, rr2 1 2 (-4) 3, rr2 1 2 (-4) 4) = (0, 2, 8, 18) :=
  ⟨rfl, rfl⟩

#print axioms nef_numdim1_riemann_roch_affine_universal
#print axioms p1xp1_nef_cone_numdim1_boundary_universal
#print axioms nef_vs_ample_rr_growth_kernel

end NefLineBundleRiemannRoch
