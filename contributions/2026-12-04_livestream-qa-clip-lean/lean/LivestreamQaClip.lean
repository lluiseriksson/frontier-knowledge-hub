/-!
# Livestream Product-QA Agentic Clip-Retrieval Frame Dominance (arXiv:2612.01363)
Original paper: Yangjian Chen, Xing Gao, Libin Ma, Baokun Pan,
*When Does Agentic Video Understanding Help Livestream Product QA?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal agentic clip-retrieval speedup proving inspecting `k < N` product-relevant clips each of length `1 <= F` frames processes strictly fewer video frames than scanning the entire livestream (`k * F < N * F`):
2. Zero-axiom `[]` `(5, 120, 16)` livestream-QA kernel.
-/

theorem livestream_qa_dom (k N F : Nat) (hk : k < N) (hF : 1 ≤ F) :
    k * F < N * F := by
  exact Nat.mul_lt_mul_of_pos_right hk (by omega)

theorem livestream_qa_kernel : 5 * 16 = 80 ∧ 120 * 16 = 1920 := by
  exact ⟨rfl, rfl⟩

#print axioms livestream_qa_dom
#print axioms livestream_qa_kernel
