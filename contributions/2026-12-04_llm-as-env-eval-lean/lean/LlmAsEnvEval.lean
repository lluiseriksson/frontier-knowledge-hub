/-!
# LLM-as-Environment Open-Ended Decision-Making Telescoping-Return Identity (arXiv:2612.02437)
Original paper: Caroline Choi, Neil Band, Nick Rui, Sandra Yang, Zeyneb Kaya, Ludwig Schmidt,
*Evaluating Open-Ended Decision-Making with LLM-as-Environment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-turn potential-reward telescopy proving summing three turn-by-turn state-score increments equals net episode gain `(v1 - v0) + (v2 - v1) + (v3 - v2) = v3 - v0` on `Int`:
2. Zero-axiom `[]` `(10, 24, 19, 37 -> +27)` LLM-as-Environment kernel.
-/

theorem llm_as_env_return_tele (v0 v1 v2 v3 : Int) :
    (v1 - v0) + (v2 - v1) + (v3 - v2) = v3 - v0 := by
  omega

theorem llm_as_env_kernel : ((24 : Int) - 10) + (19 - 24) + (37 - 19) = 37 - 10 := by
  rfl

#print axioms llm_as_env_return_tele
#print axioms llm_as_env_kernel
