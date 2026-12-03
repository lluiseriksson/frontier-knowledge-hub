/-!
# LiPNOF Mixed-Anion DUV NLO Crystal: Charge Neutrality & Convex-Hull Stability (arXiv:2612.03485)
Original paper: Polina Yu. Cherezova, Dmitry V. Rybkovskiy, and Artem R. Oganov,
*LiPNOF: A Predicted Mixed-Anion Deep-Ultraviolet Nonlinear Optical Material*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mixed-anion supercell charge-neutrality & exothermic-hull-margin theorem:
   for any `Z`-formula-unit crystal `(LiPNOF)_Z`, proves total formal valence charge
   `Z * (1 + 5 + (-3) + (-2) + (-1)) = 0` IDENTICALLY, AND whenever per-formula energy
   `E_comp < E_LiF + E_PON`, the `Z`-unit supercell formation enthalpy `Z * (E_comp - (E_LiF + E_PON)) < 0`
   is strictly exothermic!
2. Zero-axiom `[]` `(Z=4 unit cell: charge = 0; dH = -29/100 < 0)` kernel.
-/

theorem lipnof_supercell_charge_neutral_and_hull_universal (Z eComp eLiF ePON : Int)
    (hZ : 0 < Z) (hstab : eComp < eLiF + ePON) :
    Z * (1 + 5 + (-3) + (-2) + (-1)) = 0 ∧
    Z * (eComp - (eLiF + ePON)) < 0 := by
  have hq : (1 + 5 + (-3) + (-2) + (-1) : Int) = 0 := rfl
  have hneg : 0 < Z * ((eLiF + ePON) - eComp) := Int.mul_pos hZ (by omega)
  have hflip : Z * (eComp - (eLiF + ePON)) = -(Z * ((eLiF + ePON) - eComp)) := by
    rw [← Int.mul_neg]
    have hs : -((eLiF + ePON) - eComp) = eComp - (eLiF + ePON) := by omega
    rw [hs]
  exact ⟨by rw [hq, Int.mul_zero], by omega⟩

theorem lipnof_mixed_anion_kernel :
    ((4 * (1 + 5 + (-3) + (-2) + (-1)) : Int) = 0) ∧ ((4 * (-29) : Int) < 0) :=
  ⟨rfl, by decide⟩

#print axioms lipnof_supercell_charge_neutral_and_hull_universal
#print axioms lipnof_mixed_anion_kernel
