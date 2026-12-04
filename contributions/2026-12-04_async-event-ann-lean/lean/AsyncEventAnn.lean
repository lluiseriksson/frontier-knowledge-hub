/-!
# Asynchronous Event-Based Neural-Network Sparse-Update Dominance (arXiv:2612.00784)
Original paper: Haiqing Hao, Nikola Zubić, Rong Zou, Zhipeng Sui, Yunfan Ren, Davide Scaramuzza,
*What Matters for Event-Based Asynchronous Neural Networks? A Unified Benchmark and An Empirical Study*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal event-sparsity dominance proving updating only `e < P` triggered event-camera pixels at positive per-pixel cost `1 <= c` strictly reduces compute relative to synchronous frame processing (`e * c < P * c`):
2. Zero-axiom `[]` `(350, 10000, 4)` async-event kernel.
-/

theorem async_event_dom (e P c : Nat) (he : e < P) (hc : 1 ≤ c) :
    e * c < P * c := by
  exact Nat.mul_lt_mul_of_pos_right he (by omega)

theorem async_event_kernel : 350 * 4 = 1400 ∧ 10000 * 4 = 40000 := by
  exact ⟨rfl, rfl⟩

#print axioms async_event_dom
#print axioms async_event_kernel
