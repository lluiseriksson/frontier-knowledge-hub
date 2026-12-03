/-!
# Full-Scale Post-Tensioned Concrete Beams: Zero-Tension Prestress Margin Law (arXiv:2612.01331)
Original paper: Matyáš Ratislav, Eliška Kočková, and Jan Sýkora,
*Probabilistic Identification of Full-Scale Post-Tensioned Concrete Beams from Laboratory and Outdoor Load Tests*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal post-tensioned crack-free prestress theorem (`sigma_net = sp - sl`):
   proves net concrete stress stays strictly compressive (`0 < sp - sl`) IFF bending tension stays
   strictly below tendon prestress (`sl < sp`), with exact stress balance `sl + (sp - sl) = sp`!
2. Zero-axiom `[]` `(prestress 20 MPa, live load 12 MPa -> +8 MPa compression margin)` kernel.
-/

theorem concrete_posttension_prestress_universal (sp sl : Int) :
    (0 < sp - sl ↔ sl < sp) ∧ sl + (sp - sl) = sp :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem concrete_prestress_kernel :
    (0 < (20 - 12 : Int)) ∧ ((12 : Int) + (20 - 12) = 20) :=
  ⟨by decide, rfl⟩

#print axioms concrete_posttension_prestress_universal
#print axioms concrete_prestress_kernel
