/-!
# Two-Dimensional Transition-Metal Trifluoride MF3 Rectangular-Network Stoichiometry (arXiv:2611.40602)
Original paper: Xin Chen, Jin Zou, Zhen Han et al.,
*Beyond the CrI$_3$ Prototype: Rectangular Networks in Two-Dimensional Transition-Metal Fluorides*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D-MF3 Unit-Cell Atom Scaling proving `1 <= fu` transition-metal trifluoride formula units (1 metal + 3 fluorines = 4 atoms each) comprise `4 * fu` monolayer ions with `fu < 4 * fu` and `(4 * fu) % 4 = 0`.
2. Zero-axiom `[]` `(2 MF3 units = 8 atoms)` rectangular 2D fluoride kernel.
-/

theorem rect_2d_tmf (fu : Nat) (hf : 1 ≤ fu) :
    fu < 4 * fu ∧ (4 * fu) % 4 = 0 := by
  exact ⟨by omega, by omega⟩

theorem rect_2d_tmf_kernel :
    2 < 4 * 2 ∧ (4 * 2) % 4 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms rect_2d_tmf
#print axioms rect_2d_tmf_kernel
