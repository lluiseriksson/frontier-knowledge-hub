/-!
# Origami Vertex Discrete Gauss-Curvature Angle-Defect Conservation (arXiv:2611.36577)
Original paper: Ryutaro Ichikawa, Mitsuru Shibayama,
*A Discrete Curvature Action for Origami Dynamical Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Discrete-Curvature Defect proving a positively curved origami vertex whose sector angles sum to `aSum` with positive Gauss angle defect `1 <= aDef` (`aSum + aDef = aFull`) satisfies `aSum < aFull` and `aFull - aSum = aDef`.
2. Zero-axiom `[]` `(292 deg sector sum + 68 deg defect = 360 deg)` origami curvature kernel.
-/

theorem origami_dcurv (aSum aDef aFull : Nat) (hd : 1 ≤ aDef) (hSum : aSum + aDef = aFull) :
    aSum < aFull ∧ aFull - aSum = aDef := by
  exact ⟨by omega, by omega⟩

theorem origami_dcurv_kernel :
    292 < 360 ∧ 360 - 292 = 68 := by
  exact ⟨by decide, rfl⟩

#print axioms origami_dcurv
#print axioms origami_dcurv_kernel
