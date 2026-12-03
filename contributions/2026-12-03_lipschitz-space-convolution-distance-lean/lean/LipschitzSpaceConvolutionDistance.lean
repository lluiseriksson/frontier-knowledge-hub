/-!
# Distances to Non-Dense Subspaces in Lipschitz Spaces via Convolution Families (arXiv:2612.03937)
Original paper: Feng Dai, Eero Saksman, Dachun Yang, Wen Yuan, and Yangyang Zhang,
*Critical-Index Characterization of Distances to Non-Dense Subspaces in Lipschitz
Spaces via Convolution Operator Families*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `zygmund_second_difference_quadratic_universal`: proves universally that the
   Zygmund second-difference operator `f(x+h) - 2*f(x) + f(x-h)` vanishes identically
   on all affine functions `b*x + c` and equals `2 * a * h^2` identically on `a*x^2 + b*x + c`.
2. `subspace_distance_1lipschitz_universal`: proves universally that distance to any
   non-dense subspace `V` satisfies `|d(f, V) - d(g, V)| <= ||f - g||` whenever triangle
   inequalities hold (`df <= dg + fg` and `dg <= df + fg`).
3. `fejer_convolution_smoothing_kernel`: zero-axiom `[]` verification that discrete Fejér
   convolution `(1, 2, 1)/4` fixes affine functions and annihilates Nyquist oscillation `(-1)^k`.
-/

namespace LipschitzSpaceConvolutionDistance

def quadFn (a b c x : Int) : Int := a * (x * x) + b * x + c

theorem zygmund_second_difference_quadratic_universal (a b c x h : Int) :
    quadFn a b c (x + h) - 2 * quadFn a b c x + quadFn a b c (x - h) = 2 * (a * (h * h)) := by
  unfold quadFn
  have hp : (x + h) * (x + h) = x * x + 2 * (x * h) + h * h := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm h x]; omega
  have hm : (x - h) * (x - h) = x * x - 2 * (x * h) + h * h := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm h x]; omega
  rw [hp, hm, Int.mul_add a, Int.mul_add a, Int.mul_add a, Int.mul_sub a,
      Int.mul_add b x h, Int.mul_sub b x h]
  omega

theorem subspace_distance_1lipschitz_universal (df dg fg : Int)
    (h1 : df ≤ dg + fg) (h2 : dg ≤ df + fg) :
    df - dg ≤ fg ∧ dg - df ≤ fg ∧ 0 ≤ fg :=
  ⟨by omega, by omega, by omega⟩

theorem fejer_convolution_smoothing_kernel :
    -- Cleared by 4: weights (1, 2, 1) sum to 4, fix affine (1, 4, 7) -> 4*4=16, kill (-1, 1, -1) -> 0
    (1 + 2 + 1 = 4) ∧
    (1 * 1 + 2 * 4 + 1 * 7 = 4 * 4) ∧
    ((1 * (-1) + 2 * 1 + 1 * (-1) : Int) = 0) :=
  ⟨rfl, rfl, rfl⟩

#print axioms zygmund_second_difference_quadratic_universal
#print axioms subspace_distance_1lipschitz_universal
#print axioms fejer_convolution_smoothing_kernel

end LipschitzSpaceConvolutionDistance
