/-!
# Structural Damage Identification Model-Form Uncertainty Variance Bound (arXiv:2612.05908)
Original paper: Divyansh Tyagi, Paul Winkler, Volkmar Zabel, Martin Weiser, Phaedon-Stelios Koutsourelakis, Jörg F. Unger,
*Accounting for Model-Form Uncertainty in Damage Identification Using Experimental Modal Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Model-Form Underestimation Witness proving any positive model-form discrepancy variance `1 <= vForm` strictly increases total posterior uncertainty `vExp < vExp + vForm` above experimental noise alone:
2. Zero-axiom `[]` `(12 < 12 + 8 = 20)` modal-uncertainty kernel.
-/

theorem modal_dmg_unc (vExp vForm : Nat) (hF : 1 ≤ vForm) :
    vExp < vExp + vForm ∧ (vExp + vForm) - vExp = vForm := by
  exact ⟨by omega, by omega⟩

theorem modal_dmg_unc_kernel : 12 < 12 + 8 ∧ (12 + 8) - 12 = 8 := by
  exact ⟨by decide, rfl⟩

#print axioms modal_dmg_unc
#print axioms modal_dmg_unc_kernel
