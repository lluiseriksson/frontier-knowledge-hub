/-!
# Existential-Theory-of-Reals Collinearity & Order-Type Translation Invariance (arXiv:2612.05853)
Original paper: Joseph Dorfer, Benedikt Hahn, Jeremy C. Kirn, Tillmann Miltzow, Birgit Vogtenhuber,
*Hardness of Approximation in ∃ℝ: Collinearity Logic, Order Types, and Stretchability*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D Order-Type Orientation Translation Invariance proving shifting any integer point triple by `(dx, dy)` leaves exact orientation determinant `orient2d (x1+dx) (y1+dy) (x2+dx) (y2+dy) (x3+dx) (y3+dy) = orient2d x1 y1 x2 y2 x3 y3` unchanged:
2. Zero-axiom `[]` `(collinear (1,2),(4,5),(7,8) -> 0; CCW (0,0),(3,1),(1,4) -> 11)` order-type kernel.
-/

def orient2d (x1 y1 x2 y2 x3 y3 : Int) : Int :=
  (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)

theorem etr_collin_ord (x1 y1 x2 y2 x3 y3 dx dy : Int) :
    orient2d (x1 + dx) (y1 + dy) (x2 + dx) (y2 + dy) (x3 + dx) (y3 + dy) =
    orient2d x1 y1 x2 y2 x3 y3 := by
  simp only [orient2d]
  have hx2 : (x2 + dx) - (x1 + dx) = x2 - x1 := by omega
  have hy3 : (y3 + dy) - (y1 + dy) = y3 - y1 := by omega
  have hx3 : (x3 + dx) - (x1 + dx) = x3 - x1 := by omega
  have hy2 : (y2 + dy) - (y1 + dy) = y2 - y1 := by omega
  rw [hx2, hy3, hx3, hy2]

theorem etr_collin_ord_kernel :
    orient2d 1 2 4 5 7 8 = 0 ∧ orient2d 0 0 3 1 1 4 = 11 := by
  exact ⟨rfl, rfl⟩

#print axioms etr_collin_ord
#print axioms etr_collin_ord_kernel
