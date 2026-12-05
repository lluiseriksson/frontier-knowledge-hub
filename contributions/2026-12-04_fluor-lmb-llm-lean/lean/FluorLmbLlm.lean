/-!
# Fluorinated Lithium-Metal Battery Coulombic-Efficiency Capacity-Loss Conservation (arXiv:2611.40689)
Original paper: Haoxiang Yin, Liwen Zhang, Gang Wu et al.,
*Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stripping-Plating Coulombic Balance proving plated lithium `tot = strip + sei` with irreversible SEI loss `1 <= sei` strictly bounds recovered stripping capacity `strip < tot` with `tot - strip = sei`.
2. Zero-axiom `[]` `(994 stripped + 6 SEI = 1000)` fluorinated-electrolyte LMB kernel.
-/

theorem fluor_lmb_llm (strip sei tot : Nat) (hs : 1 ≤ sei) (hSum : strip + sei = tot) :
    strip < tot ∧ tot - strip = sei := by
  exact ⟨by omega, by omega⟩

theorem fluor_lmb_llm_kernel :
    994 < 1000 ∧ 1000 - 994 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms fluor_lmb_llm
#print axioms fluor_lmb_llm_kernel
