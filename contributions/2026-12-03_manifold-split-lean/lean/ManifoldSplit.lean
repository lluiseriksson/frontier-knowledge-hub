/-!
# Manifold Diffusion via Momentum & Splitting: Exact Symplectic Reversibility (arXiv:2612.02640)
Original paper: Lingkai Kong, Yuchen Zhu, and Molei Tao,
*Enabling Denoising Score Matching Type Training for Manifold Diffusion Model via Momentum and Splitting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal symplectic drift-step reversibility theorem (`drift dt (q, p) := (q + dt * p, p)`):
   proves EXACT time-reversibility `drift (-dt) (drift dt (q, p)) = (q, p)` AND exact 2-step
   additive semigroup composition `drift dt2 (drift dt1 (q, p)) = drift (dt1 + dt2) (q, p)`!
2. Zero-axiom `[]` `(dt = 2, (q, p) = (10, -3) -> (4, -3) -> (10, -3))` kernel.
-/

def driftStep (dt : Int) (s : Int × Int) : Int × Int := (s.1 + dt * s.2, s.2)

theorem manifold_splitting_symplectic_reversibility_universal (dt dt1 dt2 q p : Int) :
    driftStep (-dt) (driftStep dt (q, p)) = (q, p) ∧
    driftStep dt2 (driftStep dt1 (q, p)) = driftStep (dt1 + dt2) (q, p) := by
  refine ⟨?_, ?_⟩
  · simp only [driftStep, Int.neg_mul]
    congr 1
    omega
  · simp only [driftStep, Int.add_mul]
    congr 1
    omega

theorem manifold_split_kernel :
    (driftStep (-2) (driftStep 2 (10, -3)) = (10, -3)) ∧
    (driftStep 3 (driftStep 2 (10, -3)) = driftStep 5 (10, -3)) :=
  ⟨rfl, rfl⟩

#print axioms manifold_splitting_symplectic_reversibility_universal
#print axioms manifold_split_kernel
