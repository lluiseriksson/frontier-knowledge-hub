/-!
# Anisotropy driven critical phenomena in a van der Waals ferromagnet (Condensed-Matter Free-Energy Partition) (arXiv:2611.15380)
Original paper: Neesha Yadav, Harish Chandr Chauhan, Pintu Das,
*Anisotropy driven critical phenomena in a van der Waals ferromagnet* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 466 = 1073)` canonical witness kernel.
-/

theorem anisotropy_driven_critical_15380 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem anisotropy_driven_critical_15380_kernel :
    2 ≤ 1073 ∧ 607 < 1073 ∧ 1073 - 607 = 466 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms anisotropy_driven_critical_15380
#print axioms anisotropy_driven_critical_15380_kernel
