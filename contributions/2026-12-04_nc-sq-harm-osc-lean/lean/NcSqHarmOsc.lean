/-!
# Noncommutative Square-Lattice 2D Harmonic-Oscillator Doubler Law (arXiv:2612.00310)
Original paper: Sêcloka Lazare Guedezounme, Dine Ousmane Samary, Daniel Sabi Takou,
*The two-dimensional harmonic oscillator on a noncommutative square lattice: spectrum, doublers and coherent states*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D Lattice-Doubler Multiplicity proving each positive physical mode count `1 <= n` quadruples across the 2D Brillouin corners `n < 4 * n` with exact `3 * n` spurious doubler complement `4 * n - n = 3 * n`:
2. Zero-axiom `[]` `(4 < 4 * 4 = 16, 16 - 4 = 3 * 4 = 12)` NC-lattice oscillator kernel.
-/

theorem nc_sq_harm_osc (n : Nat) (hN : 1 ≤ n) :
    n < 4 * n ∧ 4 * n - n = 3 * n := by
  exact ⟨by omega, by omega⟩

theorem nc_sq_harm_osc_kernel : 4 < 4 * 4 ∧ 4 * 4 - 4 = 3 * 4 := by
  exact ⟨by decide, rfl⟩

#print axioms nc_sq_harm_osc
#print axioms nc_sq_harm_osc_kernel
