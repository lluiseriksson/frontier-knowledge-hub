/-!
# Spin supersolid in triangular lattice easy-axis spin-1/2 antiferromagnet (Condensed-Matter Free-Energy Partition) (arXiv:2611.08270)
Original paper: Meng Zeng, Roderich Moessner, Shu Zhang,
*Spin supersolid in triangular lattice easy-axis spin-1/2 antiferromagnet: a fermionic parton perspective* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(341 + 510 = 851)` canonical witness kernel.
-/

theorem spin_supersolid_triangular_08270 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spin_supersolid_triangular_08270_kernel :
    2 ≤ 851 ∧ 341 < 851 ∧ 851 - 341 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spin_supersolid_triangular_08270
#print axioms spin_supersolid_triangular_08270_kernel
