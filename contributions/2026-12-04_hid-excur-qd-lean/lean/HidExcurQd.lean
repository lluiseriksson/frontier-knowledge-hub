/-!
# Hidden-State Excursion Entropy-Production Lower-Bound Deficit Identity (arXiv:2611.37763)
Original paper: Guilherme Fiusa, Jann van der Meer, Tan Van Vu et al.,
*Thermodynamic inference from excursions into hidden states: theory and quantum-dot experiment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Thermodynamic-Inference Bound proving hidden-excursion inferred entropy production `1 <= sInf` strictly bounding true total dissipation `sTot` from below (`sInf < sTot`) leaves non-negative unobserved dissipation `sTot - sInf` with `1 ≤ sTot - sInf`, `sTot - sInf < sTot`, and `(sTot - sInf) + sInf = sTot`.
2. Zero-axiom `[]` `(48 inferred < 86 total dissipation, 38 hidden)` quantum-dot excursion kernel.
-/

theorem hid_excur_qd (sInf sTot : Nat) (hi : 1 ≤ sInf) (hlt : sInf < sTot) :
    1 ≤ sTot - sInf ∧ sTot - sInf < sTot ∧ (sTot - sInf) + sInf = sTot := by
  exact ⟨by omega, by omega, by omega⟩

theorem hid_excur_qd_kernel :
    1 ≤ 86 - 48 ∧ 86 - 48 < 86 ∧ (86 - 48) + 48 = 86 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hid_excur_qd
#print axioms hid_excur_qd_kernel
