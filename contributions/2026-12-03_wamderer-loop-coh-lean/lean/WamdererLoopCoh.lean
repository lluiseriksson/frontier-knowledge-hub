/-!
# WAMderer Spatially Grounded Traversal Loop-Closure Drift Bound (arXiv:2612.04359)
Original paper: Siyoon Jin, Dahyun Chung, Deokhwa Kim, Kwonyoung Kim, Seungryong Kim, Somi Jeong,
*WAMderer: Spatially Grounded World-Action Model for Coherent Traversals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-step traversal loop-closure bound proving zero-drift closed loops return to exact start pose (`p0 + d1 + d2 + d3 = p0`) and cumulative drift satisfies `|e1 + e2 + e3| <= |e1| + |e2| + |e3|`:
2. Zero-axiom `[]` loop-closure kernel.
-/

def absW (x : Int) : Int := if 0 ≤ x then x else -x

theorem wamderer_closed_loop_exact (p0 d1 d2 d3 : Int) (h : d1 + d2 + d3 = 0) :
    p0 + d1 + d2 + d3 = p0 := by
  omega

theorem wamderer_drift_l1_bound (e1 e2 e3 : Int) :
    absW (e1 + e2 + e3) ≤ absW e1 + absW e2 + absW e3 := by
  unfold absW
  split <;> split <;> split <;> split <;> omega

theorem wamderer_kernel : absW (2 + (-1) + 3) ≤ absW 2 + absW (-1) + absW 3 := by
  decide

#print axioms wamderer_closed_loop_exact
#print axioms wamderer_drift_l1_bound
#print axioms wamderer_kernel
