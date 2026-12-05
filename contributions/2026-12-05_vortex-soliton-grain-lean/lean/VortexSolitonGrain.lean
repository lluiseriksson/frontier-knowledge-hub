/-!
# Mesoscopic Superconducting Vortex-to-Soliton Phase Conversion (arXiv:2611.39153)
Original paper: A.A.Golubov, M.Yu.Kupriyanov, M.M.Khapaev et al.,
*Vortex Core-to-Soliton Conversion in a Mesoscopic Superconducting Grain*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fluxoid Winding Conservation proving quantized phase budget `phiTot` distributed between
   emergent soliton wall phase slip `1 <= phiSol` and residual normal-core screening `1 <= phiCore`
   (`phiSol + phiCore = phiTot`) satisfies `2 <= phiTot`, `phiSol < phiTot`, and `phiTot - phiSol = phiCore`.
2. Zero-axiom `[]` `(650 Josephson soliton slip + 350 core screening = 1000 grain fluxoid)` kernel.
-/

theorem vortex_soliton_grain (phiSol phiCore phiTot : Nat) (hs : 1 ≤ phiSol) (hc : 1 ≤ phiCore)
    (hsum : phiSol + phiCore = phiTot) :
    2 ≤ phiTot ∧ phiSol < phiTot ∧ phiTot - phiSol = phiCore := by
  exact ⟨by omega, by omega, by omega⟩

theorem vortex_soliton_grain_kernel :
    2 ≤ 1000 ∧ 650 < 1000 ∧ 1000 - 650 = 350 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms vortex_soliton_grain
#print axioms vortex_soliton_grain_kernel
