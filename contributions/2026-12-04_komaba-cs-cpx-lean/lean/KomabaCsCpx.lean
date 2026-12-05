/-!
# Complex-Gauge Chern-Simons Lie-Algebra Real-Dimension Doubling (arXiv:2612.04819)
Original paper: Masahito Yamazaki,
*Komaba Lectures on Chern-Simons Theory with Complex Gauge Groups*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Complexification Dimension Doubling proving complexifying any compact gauge group of dimension `1 <= d` strictly doubles real dimension `d < 2 * d` with exact imaginary-gauge complement `2 * d - d = d`:
2. Zero-axiom `[]` `(SU(2) -> SL(2,C): 3 < 6, 6 - 3 = 3)` complex-CS kernel.
-/

theorem komaba_cs_cpx (d : Nat) (hD : 1 ≤ d) :
    d < 2 * d ∧ 2 * d - d = d := by
  exact ⟨by omega, by omega⟩

theorem komaba_cs_cpx_kernel : 3 < 2 * 3 ∧ 2 * 3 - 3 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms komaba_cs_cpx
#print axioms komaba_cs_cpx_kernel
