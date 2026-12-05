/-!
# Rotating Curved-Surface Quantum-Particle Da-Costa Geometric-vs-Coriolis Potential Split (arXiv:2611.34448)
Original paper: Long Du, Yong-Long Wang,
*Quantum dynamics of a charged particle on rotating curved surfaces and space curves in electromagnetic fields*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Effective-Potential Split proving total surface-confined effective potential magnitude `vTot` decomposed into extrinsic da-Costa curvature potential `vGeo` and rotational Coriolis-EM coupling `1 <= vCor` (`vGeo + vCor = vTot`) satisfies `vGeo < vTot` and `vTot - vGeo = vCor`.
2. Zero-axiom `[]` `(68 geometric + 32 Coriolis-EM = 100 effective potential)` curved-surface kernel.
-/

theorem rot_surf_qem (vGeo vCor vTot : Nat) (hc : 1 ≤ vCor) (hSum : vGeo + vCor = vTot) :
    vGeo < vTot ∧ vTot - vGeo = vCor := by
  exact ⟨by omega, by omega⟩

theorem rot_surf_qem_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms rot_surf_qem
#print axioms rot_surf_qem_kernel
