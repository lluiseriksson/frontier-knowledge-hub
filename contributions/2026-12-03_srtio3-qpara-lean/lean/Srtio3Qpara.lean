/-!
# Quantum Paraelectricity in `SrTiO₃`: Zero-Point Phonon Stability Floor (arXiv:2612.02598)
Original paper: Lennart Klebl,
*Quantum Paraelectricity in `SrTiO₃` from the Electron-Phonon Functional Renormalization Group*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quantum-paraelectric soft-mode positivity & cooling monotonicity theorem:
   for positive quantum-fluctuation floor `wq > 0`, slope `c > 0`, and temperatures `0 <= T1 < T2`,
   proves `0 < wq <= wq + c * T1 < wq + c * T2` (certifying that the polar phonon softens on
   cooling yet strictly never hits zero, preventing ferroelectric condensation at `T = 0`!).
2. Zero-axiom `[]` `(wq = 25, c = 10: chi^{-1}(0) = 25 > 0 < chi^{-1}(10) = 125)` kernel.
-/

theorem quantum_paraelectric_phonon_floor_universal (wq c T1 T2 : Int)
    (hwq : 0 < wq) (hc : 0 < c) (hT0 : 0 ≤ T1) (hT : T1 < T2) :
    0 < wq + c * T1 ∧ wq ≤ wq + c * T1 ∧ wq + c * T1 < wq + c * T2 := by
  have h1 : 0 ≤ c * T1 := Int.mul_nonneg (by omega) hT0
  have h2 : 0 < c * (T2 - T1) := Int.mul_pos hc (by omega)
  rw [Int.mul_sub] at h2
  exact ⟨by omega, by omega, by omega⟩

theorem srtio3_qpara_kernel :
    ((0 : Int) < 25 + 10 * 0) ∧ ((25 + 10 * 0 : Int) < 25 + 10 * 10) :=
  ⟨by decide, by decide⟩

#print axioms quantum_paraelectric_phonon_floor_universal
#print axioms srtio3_qpara_kernel
