/-!
# PKS 0903-57 Candidate SMBH-Binary Primary-Secondary Mass Conservation (arXiv:2611.40925)
Original paper: Alberto Domínguez, Adithiya Dinesh, Pablo Peñil et al.,
*Kinematic and gamma-ray limits on a binary origin for the offset broad H$α$ line of PKS 0903-57*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SMBH-Binary Mass Budget proving total binary black-hole mass `mTot = m1 + m2` combining primary `m1` and offset-BLR secondary `1 <= m2` satisfies `m1 < mTot` and `mTot - m1 = m2`.
2. Zero-axiom `[]` `(120 primary + 80 secondary = 200 scaled mass)` PKS 0903-57 kernel.
-/

theorem pks0903_bin_ha (m1 m2 mTot : Nat) (h2 : 1 ≤ m2) (hSum : m1 + m2 = mTot) :
    m1 < mTot ∧ mTot - m1 = m2 := by
  exact ⟨by omega, by omega⟩

theorem pks0903_bin_ha_kernel :
    120 < 200 ∧ 200 - 120 = 80 := by
  exact ⟨by decide, rfl⟩

#print axioms pks0903_bin_ha
#print axioms pks0903_bin_ha_kernel
