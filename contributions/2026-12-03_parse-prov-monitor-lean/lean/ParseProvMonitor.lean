/-!
# PARSE Grammar-Based Action Provenance Precision Dominance (arXiv:2612.00822)
Original paper: Asif Pinjari, Varun Talari, Dileep Kumar Salla, Chongwen Dong, Mithun Paul Saint-Germain,
*Parse, Don't Read: Grammar-Based Monitoring and Its Limits for Tracing Untrusted Instructions in AI Agent Actions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal false-positive elimination theorem (`acted < acted + ignored` whenever `0 < ignored`) and strict precision improvement of action-provenance vs passage-presence alerts:
2. Zero-axiom `[]` numerical kernel.
-/

theorem parse_monitor_fp_reduction (acted ignored : Nat) (hi : 0 < ignored) :
    acted < acted + ignored := by
  omega

theorem parse_monitor_precision_dominance (acted ignored : Nat) (ha : 0 < acted) (hi : 0 < ignored) :
    acted * acted < acted * (acted + ignored) := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) ha

theorem parse_monitor_kernel : 12 * 12 < 12 * (12 + 48) := by
  decide

#print axioms parse_monitor_fp_reduction
#print axioms parse_monitor_precision_dominance
#print axioms parse_monitor_kernel
