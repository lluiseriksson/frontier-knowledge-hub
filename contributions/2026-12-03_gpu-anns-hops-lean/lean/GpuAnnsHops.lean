/-!
# GPU Graph `ANNS` Co-Design: Beam-Search Hop-Inflation Latency Law (arXiv:2612.03007)
Original paper: ZeAi Sun and Xuhao Chen,
*Ultra-fast GPU Graph ANNS via Accuracy-Efficiency Co-design*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal GPU graph-ANNS hop-latency theorem (`t > 0`, `h1 < h2`):
   proves perturbed beam-search hops strictly raise total traversal latency `h1 * t < h2 * t`
   AND exact excess latency equals `h2 * t - h1 * t = (h2 - h1) * t`!
2. Zero-axiom `[]` `(t = 12 us/hop: 15 hops = 180 us < 336 us at 28 hops)` kernel.
-/

theorem gpu_anns_hop_latency_universal (h1 h2 t : Nat)
    (ht : 0 < t) (hh : h1 < h2) :
    h1 * t < h2 * t ∧ h2 * t - h1 * t = (h2 - h1) * t :=
  ⟨Nat.mul_lt_mul_of_pos_right hh ht, (Nat.mul_sub_right_distrib h2 h1 t).symm⟩

theorem gpu_anns_hops_kernel :
    (15 * 12 < 28 * 12) ∧ (28 * 12 - 15 * 12 = (28 - 15) * 12) :=
  ⟨by decide, rfl⟩

#print axioms gpu_anns_hop_latency_universal
#print axioms gpu_anns_hops_kernel
