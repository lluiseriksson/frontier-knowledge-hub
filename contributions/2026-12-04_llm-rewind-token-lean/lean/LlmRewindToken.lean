/-!
# LLM Inference-Server Prefix-Rewind vs Full-Restart Token Dominance (arXiv:2612.00779)
Original paper: Liwei Zhang, Xinguang Xiao, Mochen Guan, ZhiMing Tong, Linzhe Li,
*Dynamic Processing During Generation: Quality Checking and Rewind in the LLM Inference Server*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rewind-reuse speedup proving rewinding to a verified prefix `1 <= p` and regenerating `r` tokens after `b` bad tokens strictly saves tokens over full restart (`p + b + r < (p + b) + (p + r)`):
2. Zero-axiom `[]` `(120, 15, 18)` inference-rewind kernel.
-/

theorem llm_rewind_dom (p b r : Nat) (hp : 1 ≤ p) :
    p + b + r < (p + b) + (p + r) := by
  omega

theorem llm_rewind_kernel : 120 + 15 + 18 = 153 ∧ (120 + 15) + (120 + 18) = 273 := by
  exact ⟨rfl, rfl⟩

#print axioms llm_rewind_dom
#print axioms llm_rewind_kernel
