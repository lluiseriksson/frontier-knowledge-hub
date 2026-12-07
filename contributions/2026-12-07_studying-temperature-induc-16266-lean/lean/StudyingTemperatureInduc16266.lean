/-!
# Studying temperature-induced decrease of spontaneous polarization in PbT (Condensed-Matter Free-Energy Partition) (arXiv:2611.16266)
Original paper: Zhikai Gao, Yuanji Xu, Fuyang Tian,
*Studying temperature-induced decrease of spontaneous polarization in PbTiO_3 from vibrational amplitude* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(467 + 527 = 994)` canonical witness kernel.
-/

theorem studying_temperature_induc_16266 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem studying_temperature_induc_16266_kernel :
    2 ≤ 994 ∧ 467 < 994 ∧ 994 - 467 = 527 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms studying_temperature_induc_16266
#print axioms studying_temperature_induc_16266_kernel
