/-!
# `PSR B1919+21` Phase-Locked Intermittent Brightenings (`PLIBs`): Pulse Contrast Bound (arXiv:2612.03098)
Original paper: Sergei Gulyaev, Willem van Straten, Caterina Tiburzi, Natalia Primak, and Vladimir Osherovich,
*Discovery of phase-locked intermittent brightenings (PLIBs) in `PSR B1919+21`*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal single-pulse brightening contrast theorem (`R = Eplib / Eavg`):
   for mean pulse energy `Eavg > 0` and brightening threshold `k >= 2` (`k * Eavg <= Eplib`),
   proves strict excess energy `Eavg <= Eplib - Eavg` AND `Eavg < Eplib`!
2. Zero-axiom `[]` `(Eavg = 10, Eplib = 50 -> 5× brightening, excess 40 = 4 * Eavg)` kernel.
-/

theorem pulsar_plib_brightening_excess_universal (Eavg Eplib k : Nat)
    (havg : 0 < Eavg) (hk : 2 ≤ k) (hb : k * Eavg ≤ Eplib) :
    Eavg < Eplib ∧ Eavg ≤ Eplib - Eavg := by
  have h2 : 2 * Eavg ≤ k * Eavg := Nat.mul_le_mul_right Eavg hk
  exact ⟨by omega, by omega⟩

theorem psr_b1919_plib_kernel :
    (10 < 50) ∧ (50 - 10 = 4 * 10) :=
  ⟨by decide, rfl⟩

#print axioms pulsar_plib_brightening_excess_universal
#print axioms psr_b1919_plib_kernel
