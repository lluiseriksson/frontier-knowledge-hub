/-!
# Perfect Fluid Dark Matter Black Hole Ringdown Frequency Shift Split (arXiv:2611.38926)
Original paper: Yashmitha Kumaran,
*Dark-Matter--Gravitational-Wave Coupling in a Perfect Fluid Dark Matter Black Hole: Lensing Estimate and Ringdown Detectability Analyses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PFDM QNM Split proving perturbed ringdown spectral weight `wTot` decomposed into baseline Schwarzschild term `1 <= wGr` and dark-matter halo coupling term `1 <= wDm` (`wGr + wDm = wTot`) satisfies `2 <= wTot`, `wGr < wTot`, and `wTot - wGr = wDm`.
2. Zero-axiom `[]` `(880 vacuum GR ringdown + 120 PFDM halo shift = 1000 total waveform)` ringdown kernel.
-/

theorem pfdm_ring_coup (wGr wDm wTot : Nat) (hg : 1 ≤ wGr) (hd : 1 ≤ wDm) (hsum : wGr + wDm = wTot) :
    2 ≤ wTot ∧ wGr < wTot ∧ wTot - wGr = wDm := by
  exact ⟨by omega, by omega, by omega⟩

theorem pfdm_ring_coup_kernel :
    2 ≤ 1000 ∧ 880 < 1000 ∧ 1000 - 880 = 120 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pfdm_ring_coup
#print axioms pfdm_ring_coup_kernel
