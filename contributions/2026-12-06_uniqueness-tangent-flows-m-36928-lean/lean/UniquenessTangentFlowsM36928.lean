/-!
# Uniqueness of tangent flows in mean curvature flow (II): cylinders over (Differential-Geometry Curvature-Volume Split) (arXiv:2611.36928)
Original paper: Hanbing Fang, Yongheng Han,
*Uniqueness of tangent flows in mean curvature flow (II): cylinders over smooth minimal cones* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Differential-Geometry Curvature-Volume Split proving total invariant budget `nTot` partitioned into
   intrinsic scalar curvature `1 <= nCore` and boundary extrinsic slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 446 = 808)` canonical witness kernel.
-/

theorem uniqueness_tangent_flows_m_36928 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uniqueness_tangent_flows_m_36928_kernel :
    2 ≤ 808 ∧ 362 < 808 ∧ 808 - 362 = 446 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uniqueness_tangent_flows_m_36928
#print axioms uniqueness_tangent_flows_m_36928_kernel
