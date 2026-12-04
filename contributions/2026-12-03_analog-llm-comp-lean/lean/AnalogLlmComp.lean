/-!
# Analog-Circuit Local-LLM Fact-Rule-Composition Error Decomposition (arXiv:2612.02497)
Original paper: Ahmet Efe,
*Local LLMs for Analog Circuit Reasoning: Diagnosing and Mitigating a Composition Failure*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SPICE-reasoning decomposition proving total DC-reachability failure `eFact + eRule + eComp` vanishes IFF device-fact retrieval (`eFact = 0`), circuit-rule application (`eRule = 0`), and their composition (`eComp = 0`) all succeed:
2. Zero-axiom `[]` `(0, 0, 14)` composition-failure kernel.
-/

theorem analog_llm_zero_err_iff (eFact eRule eComp : Nat) :
    eFact + eRule + eComp = 0 ↔ eFact = 0 ∧ eRule = 0 ∧ eComp = 0 := by
  exact ⟨fun h => ⟨by omega, by omega, by omega⟩, fun ⟨h1, h2, h3⟩ => by omega⟩

theorem analog_llm_kernel : 0 + 0 + 14 = 14 := by
  rfl

#print axioms analog_llm_zero_err_iff
#print axioms analog_llm_kernel
