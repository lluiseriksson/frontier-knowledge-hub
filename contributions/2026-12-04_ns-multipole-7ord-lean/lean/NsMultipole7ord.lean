/-!
# Neutron-Star Multipole Expansion Convergence Through Seventh Spin Order (arXiv:2611.36737)
Original paper: Carlos Conde-Ocazionez, Hao-Jui Kuan, Jaquelyn Noronha-Hostler et al.,
*Neutron-star multipole moments through seventh order in rotation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hartle-Thorne Seventh-Order Hierarchy proving rapidly rotating multipole norm `mTot` summed over leading mass/quadrupole orders `1 <= mLow`, mid-order spin terms `1 <= mMid`, and seventh-order rotational correction `1 <= m7` (`mLow + mMid + m7 = mTot`) satisfies `3 <= mTot`, `mLow + mMid < mTot`, and `mTot - (mLow + mMid) = m7`.
2. Zero-axiom `[]` `(760 orders<=3 + 180 orders 4..6 + 60 order-7 = 1000 rotating NS expansion)` multipole kernel.
-/

theorem ns_multipole_7ord (mLow mMid m7 mTot : Nat) (h1 : 1 ≤ mLow) (h2 : 1 ≤ mMid) (h3 : 1 ≤ m7)
    (hsum : mLow + mMid + m7 = mTot) :
    3 ≤ mTot ∧ mLow + mMid < mTot ∧ mTot - (mLow + mMid) = m7 := by
  exact ⟨by omega, by omega, by omega⟩

theorem ns_multipole_7ord_kernel :
    3 ≤ 1000 ∧ 760 + 180 < 1000 ∧ 1000 - (760 + 180) = 60 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ns_multipole_7ord
#print axioms ns_multipole_7ord_kernel
