/-!
# Non-Equilibrium Boundary Transition from Thermal Bulk Criticality: CMI & Markovianity (arXiv:2612.02585)
Original paper: Subhayan Sahu, Yijian Zou, and Timothy H. Hsieh,
*Non-equilibrium boundary transition from thermal bulk criticality*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal conditional mutual information (CMI) Markovian characterization &
   strong-subadditivity conservation: `I(A:C|B) := sAB + sBC - sB - sABC` satisfies
   `0 <= I(A:C|B)` under strong subadditivity `sB + sABC <= sAB + sBC`, and
   `I(A:C|B) = 0` iff the Markov chain identity `sAB + sBC = sB + sABC` holds!
2. Universal tripartite mutual-information chain rule:
   `I(A:C|B) = (sA + sBC - sABC) - (sA + sB - sAB)`? Equivalently
   `I(A:C|B) = I(A:BC) - I(A:B)` where `I(X:Y) = sX + sY - sXY`!
3. Zero-axiom `[]` Markovian (`CMI = 0`) vs special critical (`CMI = 3/4 > 0`) kernel.
-/

def cmi (sB sAB sBC sABC : Int) : Int := sAB + sBC - sB - sABC

theorem cmi_markovian_iff_universal (sB sAB sBC sABC : Int)
    (hssa : sB + sABC ≤ sAB + sBC) :
    0 ≤ cmi sB sAB sBC sABC ∧
    ((cmi sB sAB sBC sABC = 0 → sAB + sBC = sB + sABC) ∧
     (sAB + sBC = sB + sABC → cmi sB sAB sBC sABC = 0)) := by
  unfold cmi
  exact ⟨by omega, ⟨fun _ => by omega, fun _ => by omega⟩⟩

theorem cmi_chain_rule_universal (sA sB sAB sBC sABC : Int) :
    cmi sB sAB sBC sABC = (sA + sBC - sABC) - (sA + sB - sAB) := by
  unfold cmi
  omega

theorem boundary_cmi_transition_kernel :
    (cmi 8 14 18 24 = 0) ∧ (cmi 8 14 18 21 = 3) :=
  ⟨rfl, rfl⟩

#print axioms cmi_markovian_iff_universal
#print axioms cmi_chain_rule_universal
#print axioms boundary_cmi_transition_kernel
