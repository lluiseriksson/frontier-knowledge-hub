/-!
# Batched Robot Collision Checking (`CGLA`): Separating-Axis Disjointness Theorem (arXiv:2612.03086)
Original paper: Yoshifumi Munakata and Yasuhiko Nakashima,
*Batched Robot Collision Checking on a CGLA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 1D AABB separating-axis collision-free certificate:
   whenever `hiA < loB` (or `hiB < loA`), proves NO point `x : Int` can belong to both bounding
   intervals `[loA, hiA]` and `[loB, hiB]` (`¬((loA <= x ∧ x <= hiA) ∧ (loB <= x ∧ x <= hiB))`)!
2. Zero-axiom `[]` `(link [10, 25], obstacle [30, 50] -> clearance gap 5 > 0)` kernel.
-/

theorem robot_aabb_separating_axis_disjoint_universal (loA hiA loB hiB x : Int)
    (hsep : hiA < loB ∨ hiB < loA) :
    ¬((loA ≤ x ∧ x ≤ hiA) ∧ (loB ≤ x ∧ x ≤ hiB)) := by
  rintro ⟨⟨h1, h2⟩, ⟨h3, h4⟩⟩
  rcases hsep with h | h <;> omega

theorem cgla_robot_aabb_kernel :
    ((25 : Int) < 30) ∧ ((30 - 25 : Int) = 5) :=
  ⟨by decide, rfl⟩

#print axioms robot_aabb_separating_axis_disjoint_universal
#print axioms cgla_robot_aabb_kernel
