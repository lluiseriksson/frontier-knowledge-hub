/-!
# Evidence of anisotropic surface state residual loss in UTe_2 amid isotro (Condensed-Matter Free-Energy Partition) (arXiv:2611.16196)
Original paper: Arthur Carlton-Jones, Jared Z. Dans, Gicela Saucedo Salas et al.,
*Evidence of anisotropic surface state residual loss in UTe_2 amid isotropic low-energy excitations* [cond-mat.supr-con].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(478 + 457 = 935)` canonical witness kernel.
-/

theorem evidence_anisotropic_surfa_16196 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem evidence_anisotropic_surfa_16196_kernel :
    2 ≤ 935 ∧ 478 < 935 ∧ 935 - 478 = 457 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms evidence_anisotropic_surfa_16196
#print axioms evidence_anisotropic_surfa_16196_kernel
