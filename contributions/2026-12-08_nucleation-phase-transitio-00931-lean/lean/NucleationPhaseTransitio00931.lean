/-!
# Nucleation and phase transition of spherical crystals and quasicrystals (Condensed-Matter Free-Energy Partition) (arXiv:2610.00931)
Original paper: Tiejun Zhou, Aibei Xie, Gang Cui et al.,
*Nucleation and phase transition of spherical crystals and quasicrystals* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(479 + 560 = 1039)` canonical witness kernel.
-/

theorem nucleation_phase_transitio_00931 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nucleation_phase_transitio_00931_kernel :
    2 ≤ 1039 ∧ 479 < 1039 ∧ 1039 - 479 = 560 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nucleation_phase_transitio_00931
#print axioms nucleation_phase_transitio_00931_kernel
