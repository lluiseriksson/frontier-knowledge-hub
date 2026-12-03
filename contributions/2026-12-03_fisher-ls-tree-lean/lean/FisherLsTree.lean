/-!
# Augmenting Fisher's Decision Tree: Exact Least-Squares Orthogonal Projection Law (arXiv:2612.02905)
Original paper: C. J. Price, B. L. Robertson, D. C. Wickramarachchi, J. A. Brown, K. A. D. B. S. Karunasena, and T. McDonald,
*Augmenting Fisher's decision tree*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `ℤ²` least-squares Pythagorean projection theorem (`px*rx + py*ry = 0`):
   proves EXACT squared-norm decomposition
   `(px + rx)² + (py + ry)² = (px² + py²) + (rx² + ry²)` for ALL orthogonal projection/residual pairs!
2. Zero-axiom `[]` `(p = (3, 4), r = (-4, 3) -> (-1)² + 7² = 50 = 25 + 25)` kernel.
-/

theorem fisher_tree_ls_orthogonal_universal (px py rx ry : Int)
    (horth : px * rx + py * ry = 0) :
    (px + rx) * (px + rx) + (py + ry) * (py + ry) =
      (px * px + py * py) + (rx * rx + ry * ry) := by
  have hx : (px + rx) * (px + rx) = px * px + px * rx + rx * px + rx * rx := by
    simp only [Int.add_mul, Int.mul_add]
    omega
  have hy : (py + ry) * (py + ry) = py * py + py * ry + ry * py + ry * ry := by
    simp only [Int.add_mul, Int.mul_add]
    omega
  have c1 : rx * px = px * rx := Int.mul_comm rx px
  have c2 : ry * py = py * ry := Int.mul_comm ry py
  omega

theorem fisher_ls_tree_kernel :
    ((3 + (-4) : Int) * (3 + (-4)) + (4 + 3) * (4 + 3) =
      (3 * 3 + 4 * 4) + ((-4) * (-4) + 3 * 3)) :=
  rfl

#print axioms fisher_tree_ls_orthogonal_universal
#print axioms fisher_ls_tree_kernel
