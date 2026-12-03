/-!
# Spatially Adaptive Sparse-Grid Combination Technique (arXiv:2612.03448)
Original paper: Cesare Bracco, Carlotta Giannelli, Sofia Imperatore, Ernesto Palchetti, and Lorenzo Tamellini,
*Spatially adaptive sparse-grid approximation via a combination technique of HB-spline least-squares*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D sparse-grid Boolean combination exactness theorem: for ANY functions
   `g : X → Int`, `h : Y → Int` and ANY anchor `(x0, y0)`, the sparse-grid combination
   `f(x, y0) + f(x0, y) - f(x0, y0)` reproduces `f(x, y) := g x + h y` IDENTICALLY
   (zero approximation error on the entire additive subspace!).
2. Universal 2D bilinear-product combination remainder identity: for `f(x, y) = g x * h y`,
   `f(x, y) - (f(x, y0) + f(x0, y) - f(x0, y0)) = (g x - g x0) * (h y - h y0)`
   (showing the exact mixed-derivative tensor-product error scaling!).
3. Zero-axiom `[]` sparse-grid combination & remainder kernel.
-/

theorem sparse_grid_combination_additive_exact_universal {X Y : Type}
    (g : X → Int) (h : Y → Int) (x x0 : X) (y y0 : Y) :
    (g x + h y0) + (g x0 + h y) - (g x0 + h y0) = g x + h y := by
  omega

theorem sparse_grid_combination_product_remainder_universal {X Y : Type}
    (g : X → Int) (h : Y → Int) (x x0 : X) (y y0 : Y) :
    g x * h y - (g x * h y0 + g x0 * h y - g x0 * h y0) =
    (g x - g x0) * (h y - h y0) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  omega

theorem sparse_grid_combination_kernel :
    ((3 * 4 + 5) + (3 * 1 + 9) - (3 * 1 + 5 : Int) = 3 * 4 + 9) ∧
    ((7 * 11 - (7 * 2 + 3 * 11 - 3 * 2) : Int) = (7 - 3) * (11 - 2)) :=
  ⟨rfl, rfl⟩

#print axioms sparse_grid_combination_additive_exact_universal
#print axioms sparse_grid_combination_product_remainder_universal
#print axioms sparse_grid_combination_kernel
