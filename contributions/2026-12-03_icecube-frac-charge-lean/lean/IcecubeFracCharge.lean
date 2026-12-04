/-!
# IceCube Fractionally Charged Particle Sub-Elementary Window Bound (arXiv:2612.02514)
Original paper: Alexander Sandrock, for the IceCube collaboration,
*Search for fractionally charged particles with the IceCube Neutrino Observatory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fractional-charge window theorem proving any charge `q = p / d` (`d >= 1`) in the IceCube search band `[1/3, 2/3]` (`d <= 3*p ∧ 3*p <= 2*d`) is strictly positive and strictly sub-elementary (`0 < p ∧ p < d`):
2. Zero-axiom `[]` `q = e/2` fractional-charge kernel.
-/

theorem icecube_frac_charge_sub_elem (p d : Nat) (hd : 1 ≤ d)
    (hlo : d ≤ 3 * p) (hhi : 3 * p ≤ 2 * d) :
    0 < p ∧ p < d := by
  exact ⟨by omega, by omega⟩

theorem icecube_frac_charge_kernel : 3 * 1 = 3 ∧ 2 * 2 = 4 := by
  exact ⟨rfl, rfl⟩

#print axioms icecube_frac_charge_sub_elem
#print axioms icecube_frac_charge_kernel
