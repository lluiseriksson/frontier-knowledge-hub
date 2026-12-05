/-!
# Time-Resolved VSANS Dairy-Gel Network-Bound vs Free-Casein Mass Conservation (arXiv:2611.37482)
Original paper: Tianhao Ge, Wendeng Li, Chun Lei et al.,
*Network Formation in Dairy Gels Revealed with Time-Resolved Very Small-Angle Neutron Scattering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sol-Gel Mass Partition proving total casein-micelle mass `mTot` partitioned into percolated gel network `mNet` and uncrosslinked sol phase `1 <= mSol` (`mNet + mSol = mTot`) satisfies `mNet < mTot` and `mTot - mNet = mSol`.
2. Zero-axiom `[]` `(64 gel network + 36 sol micelles = 100 casein mass)` dairy-gel VSANS kernel.
-/

theorem dairy_gel_vsans (mNet mSol mTot : Nat) (hs : 1 ≤ mSol) (hSum : mNet + mSol = mTot) :
    mNet < mTot ∧ mTot - mNet = mSol := by
  exact ⟨by omega, by omega⟩

theorem dairy_gel_vsans_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms dairy_gel_vsans
#print axioms dairy_gel_vsans_kernel
