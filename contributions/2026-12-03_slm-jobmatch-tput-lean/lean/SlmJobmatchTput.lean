/-!
# Industrial Job-Person Matching Short-Output SLM Concurrency Throughput Dominance (arXiv:2612.04106)
Original paper: Fuyuan Zhang, Xiaodong Zhong, Huabi Liang, Ping Lu, Guirong Xu, Hengyuan Cao,
*Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal concurrency-capacity monotonicity proving shorter response length (`0 < lSlm <= lCot`) supports `>=` concurrent requests under any fixed token budget `b` (`b / lCot <= b / lSlm`):
2. Zero-axiom `[]` 64-vs-512 token throughput kernel.
-/

theorem slm_concurrency_dominates_cot (b lSlm lCot : Nat) (hpos : 0 < lSlm) (hle : lSlm ≤ lCot) :
    b / lCot ≤ b / lSlm := by
  have h1 : (b / lCot) * lCot ≤ b := Nat.div_mul_le_self b lCot
  have h2 : (b / lCot) * lSlm ≤ (b / lCot) * lCot := Nat.mul_le_mul_left _ hle
  exact (Nat.le_div_iff_mul_le hpos).2 (Nat.le_trans h2 h1)

theorem slm_jobmatch_kernel : 64000 / 512 = 125 ∧ 64000 / 64 = 1000 := by
  exact ⟨rfl, rfl⟩

#print axioms slm_concurrency_dominates_cot
#print axioms slm_jobmatch_kernel
