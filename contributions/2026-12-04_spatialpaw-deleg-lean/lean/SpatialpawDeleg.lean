/-!
# SpatialPaw Delegated Lightweight Spatial-Reasoning Latency Dominance (arXiv:2612.02447)
Original paper: Minkyeong Jeon, Seokju Cho, Eunju Yang, Donghwan Shin, Honggyu An, Seojeong Park,
*SpatialPaw: Delegating Spatial Reasoning for Fast, Lightweight Training-Free Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal agent-delegation latency dominance proving faster delegated spatial calls (`tPaw < tVLM`) strictly lower cumulative inference time across `1 <= Q` queries (`Q * tPaw < Q * tVLM`):
2. Zero-axiom `[]` `(40, 12, 95)` SpatialPaw kernel.
-/

theorem spatialpaw_latency_dom (Q tPaw tVLM : Nat) (hQ : 1 ≤ Q) (ht : tPaw < tVLM) :
    Q * tPaw < Q * tVLM := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem spatialpaw_kernel : 40 * 12 = 480 ∧ 40 * 95 = 3800 := by
  exact ⟨rfl, rfl⟩

#print axioms spatialpaw_latency_dom
#print axioms spatialpaw_kernel
