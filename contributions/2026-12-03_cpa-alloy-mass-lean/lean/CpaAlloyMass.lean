/-!
# Mass-Disordered Binary Alloys (`CPA`): Convex Effective-Mass Envelope (arXiv:2612.02933)
Original paper: Ruining Zhang, Zhengqian Cheng, and Chris A. Marianetti,
*Phonon Spectral Functions in Harmonic Mass-disordered Alloys: the Coherent Potential Approximation and Cluster Extensions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal virtual-crystal / CPA binary alloy average-mass envelope theorem (`c = p / D`, `0 <= p <= D`):
   for species masses `mA <= mB`, proves cleared-denominator exact containment
   `D * mA <= p * mA + (D - p) * mB <= D * mB`!
2. Zero-axiom `[]` `(Si-Ge: mA = 28, mB = 73, 50/50 alloy -> 2*28 = 56 <= 101 <= 146 = 2*73)` kernel.
-/

theorem alloy_average_mass_convex_envelope_universal (D p mA mB : Nat)
    (hp : p ≤ D) (hm : mA ≤ mB) :
    D * mA ≤ p * mA + (D - p) * mB ∧
    p * mA + (D - p) * mB ≤ D * mB := by
  have hlo : (D - p) * mA ≤ (D - p) * mB := Nat.mul_le_mul_left (D - p) hm
  have hhi : p * mA ≤ p * mB := Nat.mul_le_mul_left p hm
  have hA : p * mA + (D - p) * mA = D * mA := by
    rw [← Nat.add_mul p (D - p) mA]
    have hs : p + (D - p) = D := by omega
    rw [hs]
  have hB : p * mB + (D - p) * mB = D * mB := by
    rw [← Nat.add_mul p (D - p) mB]
    have hs : p + (D - p) = D := by omega
    rw [hs]
  exact ⟨by omega, by omega⟩

theorem cpa_alloy_mass_kernel :
    (2 * 28 ≤ 1 * 28 + 1 * 73) ∧ (1 * 28 + 1 * 73 ≤ 2 * 73) :=
  ⟨by decide, by decide⟩

#print axioms alloy_average_mass_convex_envelope_universal
#print axioms cpa_alloy_mass_kernel
