/-!
# Merging Galaxy Cluster RM J121917.6+505432.8 Three-Subcluster Mass Conservation (arXiv:2611.33941)
Original paper: Rodrigo Stancioli, David Wittman, Kyle Finner et al.,
*Multiwavelength Analysis of the Merging Cluster RM J121917.6+505432.8: A Three-way Merger in Disguise?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Three-Way Merger Mass Sum proving total weak-lensing cluster mass `mTot` summed over main core `m1`, secondary subcluster `m2`, and third disguised infalling group `1 <= m3` (`m1 + m2 + m3 = mTot`) satisfies `m1 + m2 < mTot` and `mTot - (m1 + m2) = m3`.
2. Zero-axiom `[]` `(48 + 32 + 20 = 100 total mass)` RM J1219 three-way merger kernel.
-/

theorem rm1219_3way_cl (m1 m2 m3 mTot : Nat) (h3 : 1 ≤ m3) (hSum : m1 + m2 + m3 = mTot) :
    m1 + m2 < mTot ∧ mTot - (m1 + m2) = m3 := by
  exact ⟨by omega, by omega⟩

theorem rm1219_3way_cl_kernel :
    48 + 32 < 100 ∧ 100 - (48 + 32) = 20 := by
  exact ⟨by decide, rfl⟩

#print axioms rm1219_3way_cl
#print axioms rm1219_3way_cl_kernel
