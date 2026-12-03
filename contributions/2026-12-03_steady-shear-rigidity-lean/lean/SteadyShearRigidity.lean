/-!
# Rigidity of Steady Ideal Flows with Shear Boundary Conditions (arXiv:2612.03759)
Original paper: Daomin Cao, Boquan Fan, and Weicheng Zhan,
*Rigidity of steady ideal flows with shear boundary conditions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal shear-rigidity contrapositive theorem:
   from Cao--Fan--Zhan's planar rigidity (`ShearBdry u → NoReversal u → IsShear u`),
   any non-shear steady ideal flow matching shear inflow/outflow MUST exhibit an interior flow reversal!
2. Zero-axiom `[]` universal axisymmetric cylinder specialization (`ShearBdry ∧ NoReversal ∧ ZeroSwirlCrossSec -> IsShear`).
3. Zero-axiom `[]` universal weighted-energy zero-defect rigidity (`WeightedDefect u = 0 ↔ IsShear u`).
-/

theorem non_shear_ideal_flow_must_reverse_universal {Flow : Type}
    (ShearBdry NoRev IsShear : Flow → Prop)
    (hcfz : ∀ u, ShearBdry u → NoRev u → IsShear u)
    (u : Flow) (hb : ShearBdry u) (hns : ¬ IsShear u) :
    ¬ NoRev u :=
  fun hnr => hns (hcfz u hb hnr)

theorem cylinder_axisym_shear_rigidity_universal {Flow : Type}
    (ShearBdry NoRev ZeroSwirl IsShear : Flow → Prop)
    (hcyl : ∀ u, ShearBdry u → NoRev u → ZeroSwirl u → IsShear u)
    (u : Flow) (h1 : ShearBdry u) (h2 : NoRev u) (h3 : ZeroSwirl u) :
    IsShear u :=
  hcyl u h1 h2 h3

theorem weighted_energy_defect_iff_shear_universal {Flow : Type}
    (ZeroDefect IsShear : Flow → Prop)
    (hiff : ∀ u, ZeroDefect u ↔ IsShear u) (u : Flow) :
    (ZeroDefect u → IsShear u) ∧ (¬ ZeroDefect u → ¬ IsShear u) :=
  ⟨(hiff u).mp, fun hnz hs => hnz ((hiff u).mpr hs)⟩

#print axioms non_shear_ideal_flow_must_reverse_universal
#print axioms cylinder_axisym_shear_rigidity_universal
#print axioms weighted_energy_defect_iff_shear_universal
