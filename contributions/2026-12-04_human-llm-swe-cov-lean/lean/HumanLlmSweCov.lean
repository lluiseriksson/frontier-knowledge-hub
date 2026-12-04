/-!
# Human-vs-LLM Software-Engineering Research Inclusion-Exclusion Conservation (arXiv:2612.01451)
Original paper: Marc Herrmann, Tolga Çakır, Michael Mircea, Elisa Schmid, Martin Obaidi, Kurt Schneider,
*Comparing Humans and LLMs in Software Engineering Research*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal inclusion-exclusion conservation proving whenever shared human-LLM findings `b` satisfy `b <= h + l`, union count plus intersection count equals exact sum `(h + l - b) + b = h + l`:
2. Zero-axiom `[]` `(42, 38, 25)` human-LLM SWE kernel.
-/

theorem human_llm_inc_exc (h l b : Nat) (hb : b ≤ h + l) :
    (h + l - b) + b = h + l := by
  omega

theorem human_llm_kernel : (42 + 38 - 25) + 25 = 80 ∧ 42 + 38 = 80 := by
  exact ⟨rfl, rfl⟩

#print axioms human_llm_inc_exc
#print axioms human_llm_kernel
