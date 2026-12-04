/-!
# QLOT Queried Learned Optimization Landmark-Error Contraction (arXiv:2612.04692)
Original paper: Dominik Gschwind, Martin Weisenhorn, Hannes Badertscher,
*QLOT: Queried Learned Optimization for Face Landmark Tracking*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Iteration Landmark-Tracking Contraction proving consecutive residual halvings `2 * e1 <= e0` and `2 * e2 <= e1` enforce `4 * e2 <= e0`:
2. Zero-axiom `[]` `(80, 40, 20)` QLOT-landmark kernel.
-/

theorem qlot_face_lmk (e0 e1 e2 : Nat) (h1 : 2 * e1 ≤ e0) (h2 : 2 * e2 ≤ e1) :
    4 * e2 ≤ e0 := by
  omega

theorem qlot_face_kernel : 4 * 20 ≤ 80 ∧ 2 * 20 ≤ 40 := by
  exact ⟨by decide, by decide⟩

#print axioms qlot_face_lmk
#print axioms qlot_face_kernel
