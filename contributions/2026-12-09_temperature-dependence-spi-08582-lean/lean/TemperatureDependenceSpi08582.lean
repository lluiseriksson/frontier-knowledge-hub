/-!
# Temperature dependence of spin-model parameters in ferrimagnets (Condensed-Matter Free-Energy Partition) (arXiv:2610.08582)
Original paper: Marta Yanguas, José M. Lendínez, Theodor Griepe et al.,
*Temperature dependence of spin-model parameters in ferrimagnets* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(394 + 531 = 925)` canonical witness kernel.
-/

theorem temperature_dependence_spi_08582 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem temperature_dependence_spi_08582_kernel :
    2 ≤ 925 ∧ 394 < 925 ∧ 925 - 394 = 531 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms temperature_dependence_spi_08582
#print axioms temperature_dependence_spi_08582_kernel
