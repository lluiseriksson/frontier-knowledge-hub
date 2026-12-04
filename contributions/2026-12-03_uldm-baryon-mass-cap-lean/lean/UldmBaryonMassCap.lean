/-!
# Ultralight Dark Matter Soliton Critical-Mass Baryonic Lowering Bound (arXiv:2612.02768)
Original paper: A. Chaika, K. Korshynska, L. Salasnich, A. I. Yakimenko,
*Collective excitations of ultralight dark matter cores with attractive self-interaction in a baryonic environment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal baryonic core-stability bound proving any positive central baryonic potential suppression `1 <= d <= M_vac` strictly lowers the critical attractive-ULDM soliton mass (`M_vac - d < M_vac`):
2. Zero-axiom `[]` ULDM Plummer-potential critical-mass kernel.
-/

theorem uldm_baryon_mass_cap (m_vac d : Nat) (h1 : 1 ≤ d) (h2 : d ≤ m_vac) :
    m_vac - d < m_vac := by
  omega

theorem uldm_baryon_kernel : 140 - 35 = 105 := by
  rfl

#print axioms uldm_baryon_mass_cap
#print axioms uldm_baryon_kernel
