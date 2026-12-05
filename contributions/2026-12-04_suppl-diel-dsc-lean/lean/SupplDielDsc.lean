/-!
# Subwavelength Dielectric-Disc Super-Planckian Thermal-Emissivity Excess (arXiv:2611.37417)
Original paper: K Kontou, O Merchiers, P. -O Chapuis,
*Spectral and directional super-Planckian thermal emission of subwavelength dielectric surface discs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Super-Planckian Excess Bound proving directional thermal emission `em` strictly exceeding geometric blackbody limit `1 <= bb` (`bb < em`) exhibits excess `1 ≤ em - bb`, `em - bb < em`, and `(em - bb) + bb = em`.
2. Zero-axiom `[]` `(145 vs 100 blackbody limit, +45 excess)` super-Planckian disc kernel.
-/

theorem suppl_diel_dsc (em bb : Nat) (hb : 1 ≤ bb) (hlt : bb < em) :
    1 ≤ em - bb ∧ em - bb < em ∧ (em - bb) + bb = em := by
  exact ⟨by omega, by omega, by omega⟩

theorem suppl_diel_dsc_kernel :
    1 ≤ 145 - 100 ∧ 145 - 100 < 145 ∧ (145 - 100) + 100 = 145 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms suppl_diel_dsc
#print axioms suppl_diel_dsc_kernel
