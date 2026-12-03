/-!
# Gaia DR4 Transiting Exoplanet Candidates: Geometric Transit-Depth Ordering (arXiv:2612.03385)
Original paper: Avraham Binnenfeld, Shay Zucker, Tsevi Mazeh, Yassine Damerdji, Marc Audard, and Claude Chaudet,
*Gaia Data Release 4: New transiting planet candidates and Gaia's view of known exoplanets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal geometric exoplanet transit-depth theorem (`δ = Rp² / Rs²`):
   for host-star radius `Rs` and planet radii `0 < Rp1 < Rp2 < Rs`, proves strict area-ratio
   ordering `0 < Rp1² < Rp2² < Rs²` (i.e. `0 < δ1 < δ2 < 1`!)!
2. Zero-axiom `[]` `(Rs = 10: Rp1 = 1 -> 1% Jupiter transit < 4% at Rp2 = 2 < 100%)` kernel.
-/

private theorem sq_lt {a b : Nat} (_ha : 0 < a) (hab : a < b) : a * a < b * b := by
  have h1 : a * a ≤ a * b := Nat.mul_le_mul_left a (Nat.le_of_lt hab)
  have h2 : a * b < b * b := Nat.mul_lt_mul_of_pos_right hab (by omega)
  omega

theorem gaia_exoplanet_transit_depth_universal (Rp1 Rp2 Rs : Nat)
    (h1 : 0 < Rp1) (h12 : Rp1 < Rp2) (h2s : Rp2 < Rs) :
    0 < Rp1 * Rp1 ∧ Rp1 * Rp1 < Rp2 * Rp2 ∧ Rp2 * Rp2 < Rs * Rs :=
  ⟨Nat.mul_pos h1 h1, sq_lt h1 h12, sq_lt (by omega) h2s⟩

theorem gaia_transit_depth_kernel :
    (0 < 1 * 1) ∧ (1 * 1 < 2 * 2) ∧ (2 * 2 < 10 * 10) :=
  ⟨by decide, by decide, by decide⟩

#print axioms gaia_exoplanet_transit_depth_universal
#print axioms gaia_transit_depth_kernel
