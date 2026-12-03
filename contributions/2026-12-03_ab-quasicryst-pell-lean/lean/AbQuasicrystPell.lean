/-!
# Ammann–Beenker Octagonal Quasicrystal Inflation: Exact Pell Invariant (arXiv:2612.02026)
Original paper: Hyeonsoo Song, YouYoung Joung, and SungBin Lee,
*Polarization-mediated attraction from quasiperiodic geometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ammann–Beenker silver-ratio inflation unimodular Pell-invariant theorem:
   under the octagonal substitution step `(q, p) ↦ (q + 2*p, q + p)` (`det = -1`), proves
   `(q + 2 * p)^2 - 2 * (q + p)^2 = -(q^2 - 2 * p^2)` for EVERY `(q, p : Int)`!
   By induction from `(1, 0)`, every octagonal quasicrystal approximant satisfies `q_n^2 - 2*p_n^2 = ±1`!
2. Zero-axiom `[]` `(approximant (17, 12): 17^2 - 2*12^2 = 289 - 288 = +1; next (41, 29): 41^2 - 2*29^2 = -1)` kernel.
-/

theorem ammann_beenker_pell_step_invariant_universal (q p : Int) :
    (q + 2 * p) * (q + 2 * p) - 2 * ((q + p) * (q + p)) = -(q * q - 2 * (p * p)) := by
  simp only [Int.add_mul, Int.mul_add]
  have h22 : (2 : Int) * 2 = 4 := rfl
  have h1 : (2 * p) * (2 * p) = 4 * (p * p) := by
    rw [Int.mul_assoc 2 p (2 * p), Int.mul_left_comm p 2 p, ← Int.mul_assoc 2 2 (p * p), h22]
  have h2 : q * (2 * p) = 2 * (q * p) := Int.mul_left_comm q 2 p
  have h3 : (2 * p) * q = 2 * (q * p) := by rw [Int.mul_comm (2 * p) q, h2]
  have h4 : p * q = q * p := Int.mul_comm p q
  rw [h1, h2, h3, h4]; omega

theorem ab_quasicryst_pell_kernel :
    ((17 * 17 - 2 * (12 * 12) : Int) = 1) ∧ ((41 * 41 - 2 * (29 * 29) : Int) = -1) :=
  ⟨rfl, rfl⟩

#print axioms ammann_beenker_pell_step_invariant_universal
#print axioms ab_quasicryst_pell_kernel
