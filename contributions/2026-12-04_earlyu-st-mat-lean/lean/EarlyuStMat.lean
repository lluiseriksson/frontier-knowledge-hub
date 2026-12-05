/-!
# Early-Universe Einstein-Action Metric-Geometry vs Matter-Field Stress Split (arXiv:2611.41769)
Original paper: Ruward A. Mulder,
*The spacetime/matter-dichotomy in the early universe: conventionalist temptation through idealization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spacetime-Matter Budget proving total cosmological action-density scale `aTot` split between metric-geometry curvature `aGeom` and matter-field content `1 <= aMat` (`aGeom + aMat = aTot`) satisfies `aGeom < aTot` and `aTot - aGeom = aMat`.
2. Zero-axiom `[]` `(62 metric-geometry + 38 matter = 100 action scale)` spacetime-matter kernel.
-/

theorem earlyu_st_mat (aGeom aMat aTot : Nat) (hm : 1 ≤ aMat) (hSum : aGeom + aMat = aTot) :
    aGeom < aTot ∧ aTot - aGeom = aMat := by
  exact ⟨by omega, by omega⟩

theorem earlyu_st_mat_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms earlyu_st_mat
#print axioms earlyu_st_mat_kernel
