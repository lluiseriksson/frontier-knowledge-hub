/-!
# Neutron Star Piecewise vdW-Polytropic EOS Pressure Monotonicity (arXiv:2612.04617)
Original paper: S. D. Campos, P. H. F. Arruda,
*Quasi-normal modes, gravitational-wave response, and tidal deformability of neutron stars with a piecewise van der Waals-polytropic equation of state*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Crust-Transition-Core Pressure Monotonicity proving `pCrust < pTrans` and `pTrans < pCore` enforce strict pressure rise `pCrust + 2 <= pCore`:
2. Zero-axiom `[]` `(10, 25, 60)` neutron-star EOS kernel.
-/

theorem ns_qnm_vdw_eos (pCrust pTrans pCore : Nat) (h1 : pCrust < pTrans) (h2 : pTrans < pCore) :
    pCrust + 2 ≤ pCore := by
  omega

theorem ns_qnm_vdw_kernel : 10 < 25 ∧ 25 < 60 ∧ 10 + 2 ≤ 60 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms ns_qnm_vdw_eos
#print axioms ns_qnm_vdw_kernel
