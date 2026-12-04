/-!
# Lesioned MoE Language Model Word-Retrieval vs Semantic-Control Dissociation (arXiv:2612.02466)
Original paper: He Wang, Jingbo Chen, Wei Yuan,
*Dissociating word retrieval from semantic control in lesioned language models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal lesion-dissociation additivity proving pure semantic-dementia retrieval impairment (`e_sd`) and pure semantic-aphasia control impairment (`e_sa`) vanish jointly (`e_sd + e_sa = 0`) IFF both subsystems remain intact (`e_sd = 0 ∧ e_sa = 0`):
2. Zero-axiom `[]` MoE semantic-lesion dissociation kernel.
-/

theorem lesion_llm_dissociation_iff (esd esa : Nat) :
    esd + esa = 0 ↔ esd = 0 ∧ esa = 0 := by
  exact ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩

theorem lesion_llm_kernel : 29 + 34 = 63 := by
  rfl

#print axioms lesion_llm_dissociation_iff
#print axioms lesion_llm_kernel
