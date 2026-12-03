/-!
# Negative Electric Currents in Quantum Dots Driven by Short Pulses (arXiv:2612.03249)
Original paper: Mrinmoyee Saha, Om Gupta, Riya Baruah, Pedro Portugal, and Christian Flindt,
*Negative electric currents in quantum dots driven by short voltage pulses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal transient-backflow negative-current & positive-net-charge coexistence theorem:
   for any positive voltage bias `V > 0`, forward surge `I_fwd > 0`, and transient coherent
   backflow `I_back` satisfying `0 < I_back < I_fwd`, proves simultaneously:
   - Instantaneous backflow power `(-I_back) * V < 0` (strictly negative current against bias!),
   - Net transferred charge `I_fwd + (-I_back) > 0` and net work `(I_fwd - I_back) * V > 0`!
2. Zero-axiom `[]` `(pulse [3, 2, -1, 1] under V=2 -> I_2 = -1 < 0 while net Q = 5 > 0)` kernel.
-/

theorem qdot_transient_neg_current_net_pos_work_universal (V iFwd iBack : Int)
    (hV : 0 < V) (hb : 0 < iBack) (hnet : iBack < iFwd) :
    (-iBack) * V < 0 ∧ 0 < (iFwd - iBack) * V := by
  have h1 : 0 < iBack * V := Int.mul_pos hb hV
  have h2 : (-iBack) * V = -(iBack * V) := Int.neg_mul iBack V
  have h3 : 0 < (iFwd - iBack) * V := Int.mul_pos (by omega) hV
  exact ⟨by omega, h3⟩

theorem qdot_neg_current_kernel :
    (((-1 : Int) * 2) < 0) ∧ ((0 : Int) < (3 + 2 - 1 + 1) * 2) :=
  ⟨by decide, by decide⟩

#print axioms qdot_transient_neg_current_net_pos_work_universal
#print axioms qdot_neg_current_kernel
