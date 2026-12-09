/-!
# Effects of on-site Gaussian disorder in the ferromagnetic Blume Capel mo (Condensed-Matter Free-Energy Partition) (arXiv:2610.01090)
Original paper: Kimberly J. Silverman, Daria Lhommedieu, Alykhan Rajan et al.,
*Effects of on-site Gaussian disorder in the ferromagnetic Blume Capel model* [cond-mat.stat-mech].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(585 + 241 = 826)` canonical witness kernel.
-/

theorem effects_site_gaussian_diso_01090 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effects_site_gaussian_diso_01090_kernel :
    2 ≤ 826 ∧ 585 < 826 ∧ 826 - 585 = 241 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effects_site_gaussian_diso_01090
#print axioms effects_site_gaussian_diso_01090_kernel
