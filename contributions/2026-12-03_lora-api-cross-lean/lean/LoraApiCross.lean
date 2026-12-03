/-!
# Self-Hosted LoRA Fine-Tuning vs Frontier API: Exact Break-Even Crossover Law (arXiv:2612.03778)
Original paper: Gaston Besanson,
*Where Self-Hosted Fine-Tuning Overtakes Frontier In-Context Learning: A Measured Crossover on a Bounded Classification Task*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal self-hosted-vs-API break-even crossover theorem (`cloc ≤ capi`):
   proves self-hosted total cost strictly beats frontier API (`Ctrain + N * cloc < N * capi`)
   IFF amortized per-query savings strictly exceed training cost (`Ctrain < N * (capi - cloc)`)!
2. Zero-axiom `[]` `(Ctrain = 1000, cloc = 2, capi = 12: N = 100 ties at 1200; N = 101 -> 1202 < 1212)` kernel.
-/

theorem lora_vs_api_breakeven_universal (Ctrain N cloc capi : Nat)
    (hcheap : cloc ≤ capi) :
    Ctrain + N * cloc < N * capi ↔ Ctrain < N * (capi - cloc) := by
  have hsub : N * (capi - cloc) = N * capi - N * cloc := Nat.mul_sub_left_distrib N capi cloc
  have hle : N * cloc ≤ N * capi := Nat.mul_le_mul_left N hcheap
  rw [hsub]
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem lora_api_cross_kernel :
    (1000 + 101 * 2 < 101 * 12) ∧ (1000 + 100 * 2 = 100 * 12) :=
  ⟨by decide, rfl⟩

#print axioms lora_vs_api_breakeven_universal
#print axioms lora_api_cross_kernel
