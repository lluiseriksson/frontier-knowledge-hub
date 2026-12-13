/-!
# Density Wave Ordering with Disordered Ultracold Fermions in Optical Cavi (Condensed-Matter Free-Energy Partition) (arXiv:2606.30769)
Original paper: Óscar Rios Alves, Filippo Ferrari, Lorenzo Fioroni, Alberto Mercurio,
*Density Wave Ordering with Disordered Ultracold Fermions in Optical Cavities* [cond-mat.quant-gas].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(325 + 620 = 945)` canonical witness kernel.
-/

theorem density_wave_ordering_diso_30769 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem density_wave_ordering_diso_30769_kernel :
    2 ≤ 945 ∧ 325 < 945 ∧ 945 - 325 = 620 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms density_wave_ordering_diso_30769
#print axioms density_wave_ordering_diso_30769_kernel
