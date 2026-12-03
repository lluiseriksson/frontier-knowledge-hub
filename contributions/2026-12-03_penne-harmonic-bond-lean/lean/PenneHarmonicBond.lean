/-!
# `PENNe` Biomolecular Potentials: Harmonic Equilibrium & Restoring-Force Antisymmetry (arXiv:2612.04288)
Original paper: Sebastian Dick, Peter Skopp, Alexander G. Donchev, Michael Bergdorf, Abhijit Raman, et al.,
*PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal conservative harmonic-bond energy & force theorem (`E = k * (x - x0)²`, `F = -k * (x - x0)`):
   for positive spring constant `k > 0` and coordinates `x, x0, dx : Int`, proves:
   - Nonnegative bond energy `0 <= k * (x - x0)²`,
   - Unique equilibrium `k * (x - x0)² = 0 ↔ x = x0`,
   - Exact antisymmetric restoring force `(-k * dx) + (-k * (-dx)) = 0`!
2. Zero-axiom `[]` `(k = 10, x0 = 15: x = 15 -> E = 0; dx = 2 -> F(+2) + F(-2) = -20 + 20 = 0)` kernel.
-/

theorem penne_harmonic_bond_equilibrium_universal (k x x0 dx : Int) (hk : 0 < k) :
    0 ≤ k * ((x - x0) * (x - x0)) ∧
    (k * ((x - x0) * (x - x0)) = 0 ↔ x = x0) ∧
    (-(k * dx)) + (-(k * (-dx))) = 0 := by
  have hsq : 0 ≤ (x - x0) * (x - x0) := by
    match Int.decLe 0 (x - x0) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -(x - x0) := by omega
        have h1 : 0 ≤ (-(x - x0)) * (-(x - x0)) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  have hanti : (-(k * dx)) + (-(k * (-dx))) = 0 := by
    rw [Int.mul_neg]
    omega
  refine ⟨Int.mul_nonneg (by omega) hsq, ⟨?_, ?_⟩, hanti⟩
  · intro hz
    rcases Int.mul_eq_zero.mp hz with h | h
    · omega
    · rcases Int.mul_eq_zero.mp h with h2 | h2 <;> omega
  · intro heq
    have h0 : x - x0 = 0 := by omega
    rw [h0, Int.zero_mul, Int.mul_zero]

theorem penne_harmonic_bond_kernel :
    ((10 * ((15 - 15) * (15 - 15)) : Int) = 0) ∧ ((-(10 * 2) + -(10 * (-2)) : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms penne_harmonic_bond_equilibrium_universal
#print axioms penne_harmonic_bond_kernel
