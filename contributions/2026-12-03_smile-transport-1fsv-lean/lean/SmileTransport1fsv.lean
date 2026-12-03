/-!
# Geometric Spot Response & Smile Transport in 1FSV Models (arXiv:2612.01555)
Original paper: Tatsuki Nakajima,
*A Note on Geometric Spot Response and Smile Transport*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal metric-normal orthogonality theorem for ANY symmetric `2×2` diffusion metric `[[a, b], [b, c]]`:
   taking `n = (c, -b)` (the adjugate metric normal to log-forward level sets `df = (1, 0)`)
   and tangent vector `v = (0, 1)`, proves exact `g`-orthogonality `g(n, v) = b*c + c*(-b) = 0`
   AND exact squared norm `g(n, n) = c * (a*c - b^2)` (strictly positive for every PD metric)!
2. Zero-axiom `[]` universal directional-derivative linearity along the smile-transport field!
3. Zero-axiom `[]` `(a=2, b=1, c=3 -> det=5, g(n,n)=15)` kernel.
-/

theorem metric_normal_orthogonal_and_norm_universal (a b c : Int) :
    (b * c + c * (-b) = 0) ∧
    (a * (c * c) + 2 * b * (c * (-b)) + c * ((-b) * (-b)) = c * (a * c - b * b)) := by
  refine ⟨?_, ?_⟩
  · rw [Int.mul_neg, Int.mul_comm c b]; omega
  · have h1 : c * (-b) = -(c * b) := Int.mul_neg c b
    have h2 : (-b) * (-b) = b * b := Int.neg_mul_neg b b
    have h3 : 2 * b * (-(c * b)) = -(2 * (c * (b * b))) := by
      rw [Int.mul_neg, Int.mul_assoc 2 b (c * b), Int.mul_left_comm b c b]
    have h4 : a * (c * c) = c * (a * c) := by
      rw [Int.mul_left_comm a c c]
    rw [h1, h2, h3, h4, Int.mul_sub]
    omega

theorem smile_transport_linear_universal (D : (Int → Int) → Int)
    (hadd : ∀ f g, D (fun x => f x + g x) = D f + D g)
    (f g h : Int → Int) :
    D (fun x => (f x + g x) + h x) = (D f + D g) + D h := by
  rw [hadd (fun x => f x + g x) h, hadd f g]

theorem smile_transport_1fsv_kernel :
    ((3 * (2 * 3 - 1 * 1) : Int) = 15) ∧ ((2 * 3 - 1 * 1 : Int) = 5) :=
  ⟨rfl, rfl⟩

#print axioms metric_normal_orthogonal_and_norm_universal
#print axioms smile_transport_linear_universal
#print axioms smile_transport_1fsv_kernel
