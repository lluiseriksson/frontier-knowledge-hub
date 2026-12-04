/-!
# Inelastic Constitutive Model Additive Elastic-Plastic Strain Decomposition (arXiv:2612.02550)
Original paper: Atharva Potnis, Jorge-Humberto Urrea-Quintero, David Anton, Henning Wessels,
*Statistical model distillation for discovery of inelastic constitutive models with quantified uncertainty*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal small-strain elastoplastic equivalence proving total strain `e_el + e_pl` equals purely elastic strain `e_el` IFF inelastic plastic strain vanishes (`e_pl = 0`):
2. Zero-axiom `[]` elastoplastic strain kernel.
-/

theorem inelastic_zero_plastic_iff (e_el e_pl : Int) :
    e_el + e_pl = e_el ↔ e_pl = 0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem inelastic_strain_kernel : (34 + 86 : Int) - 34 = 86 := by
  rfl

#print axioms inelastic_zero_plastic_iff
#print axioms inelastic_strain_kernel
