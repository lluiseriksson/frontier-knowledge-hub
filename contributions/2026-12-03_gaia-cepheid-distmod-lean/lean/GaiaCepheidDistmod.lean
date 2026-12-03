/-!
# Gaia DR4 Classical Cepheids: Distance-Modulus Ordering & Extinction-Bias Theorem (arXiv:2612.03559)
Original paper: V. Ripepi, R. Molinaro, G. Clementini, S. Leccia, M. Marconi, and A. Garofalo,
*Gaia Data Release 4 - Specific processing and validation of all-sky RR Lyrae and Cepheid stars - The Cepheid sample*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cepheid distance-modulus & interstellar-extinction bias theorem (`μ = m - M - A`):
   for intrinsic absolute magnitude `M`, positive extinction `A > 0`, and apparent magnitudes
   `m1 < m2`, proves:
   - True distance modulus is strictly ordered `m1 - M - A < m2 - M - A`,
   - Ignoring dust extinction strictly overestimates distance modulus: `m1 - M - A < m1 - M`!
2. Zero-axiom `[]` `(m1 = 80, m2 = 120, M = -40, A = 5 -> μ1 = 115 < 155 = μ2, biased = 120 > 115)` kernel.
-/

theorem cepheid_distance_modulus_extinction_universal (m1 m2 M A : Int)
    (hm : m1 < m2) (hA : 0 < A) :
    m1 - M - A < m2 - M - A ∧ m1 - M - A < m1 - M :=
  ⟨by omega, by omega⟩

theorem gaia_cepheid_distmod_kernel :
    ((80 - (-40) - 5 : Int) = 115) ∧ ((120 - (-40) - 5 : Int) = 155) ∧ ((115 : Int) < 120) :=
  ⟨rfl, rfl, by decide⟩

#print axioms cepheid_distance_modulus_extinction_universal
#print axioms gaia_cepheid_distmod_kernel
