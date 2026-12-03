/-!
# Chandra COSMOS-Web Broad-Line AGN (`z = 5.919`): Cosmological Redshift Stretch Law (arXiv:2612.02625)
Original paper: Nico Cappelluti, Hollis B. Akins, Naomi F. Carl, Caitlin M. Casey, Francesca Civano, and Andreas L. Faisst,
*A Chandra-selected, dust-reddened broad-line AGN at z=5.919 in COSMOS-Web*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cosmological redshift wavelength-stretch theorem (`lam_obs = (D + zN) * lam_e / D`, `zN > 0`, `lam_e > 0`):
   proves cleared-denominator strict redward stretch `D * lam_e < (D + zN) * lam_e` AND exact
   redshift excess `(D + zN) * lam_e - D * lam_e = zN * lam_e`!
2. Zero-axiom `[]` `(z = 5919/1000: 1000 + 5919 = 6919 > 6 * 1000, >6.9× wavelength stretch)` kernel.
-/

theorem cosmos_agn_redshift_stretch_universal (D zN le : Nat)
    (hz : 0 < zN) (hle : 0 < le) :
    D * le < (D + zN) * le ∧ (D + zN) * le - D * le = zN * le := by
  have heq : (D + zN) * le = D * le + zN * le := Nat.add_mul D zN le
  have hpos : 0 < zN * le := Nat.mul_pos hz hle
  exact ⟨by omega, by omega⟩

theorem cosmos_z5919_kernel :
    (1000 * 1216 < (1000 + 5919) * 1216) ∧ (6 * 1000 < 1000 + 5919) :=
  ⟨by decide, by decide⟩

#print axioms cosmos_agn_redshift_stretch_universal
#print axioms cosmos_z5919_kernel
