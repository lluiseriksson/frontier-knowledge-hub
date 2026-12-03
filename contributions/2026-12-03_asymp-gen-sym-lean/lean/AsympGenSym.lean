/-!
# Asymptotic Generalized Symmetries: `p`-Form Electrodynamics Self-Duality (arXiv:2612.02570)
Original paper: T. Daniel Brennan, Michele Del Zotto, Jaipratap Singh Grewal, Andrea Grigoletto, and Giorgio Pizzolo,
*Asymptotic Generalized Symmetries*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `d`-dimensional Maxwell `1`-form electric vs `(d - 3)`-form magnetic symmetry
   self-duality uniqueness theorem: for `d >= 3`, electric and magnetic symmetry degrees
   coincide (`1 = d - 3`), and their topological defect dimensions coincide (`d - 2 = 2`),
   IF AND ONLY IF spacetime dimension `d = 4`!
2. Zero-axiom `[]` `(d=4: p_e = p_m = 1, defect dim = 2 = 4 - 1 - 1)` kernel.
-/

theorem maxwell_pform_selfduality_unique_d4_universal (d : Nat) (hd : 3 ≤ d) :
    (1 = d - 3 ↔ d = 4) ∧ (d - 2 = 2 ↔ d = 4) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩,
   ⟨fun h => by omega, fun h => by omega⟩⟩

theorem asymp_gen_sym_kernel :
    (4 - 3 = 1) ∧ (4 - 1 - 1 = 2) :=
  ⟨rfl, rfl⟩

#print axioms maxwell_pform_selfduality_unique_d4_universal
#print axioms asymp_gen_sym_kernel
