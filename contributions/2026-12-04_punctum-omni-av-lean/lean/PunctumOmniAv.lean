/-!
# PunctumOmni Temporally Grounded Audiovisual Evidence-Span Partition (arXiv:2612.05855)
Original paper: Abduljalil Radman, Iram Fatima Aulakh, Ines Riahi, Zixin Guo, Jorma Laaksonen,
*PunctumOmni: An Evidence-Centric Audiovisual Question Answering Dataset for Temporally Grounded Omni-MLLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Temporal-Grounding Partition Conservation proving an audiovisual evidence interval `[tS, tE] ⊆ [0, T]` splits full clip duration into pre-evidence, evidence, and post-evidence segments `tS + (tE - tS) + (T - tE) = T` with `tE - tS <= T`:
2. Zero-axiom `[]` `(12 + (28 - 12) + (120 - 28) = 120)` PunctumOmni kernel.
-/

theorem punctum_omni_av (tS tE T : Nat) (h1 : tS ≤ tE) (h2 : tE ≤ T) :
    tE - tS ≤ T ∧ tS + (tE - tS) + (T - tE) = T := by
  exact ⟨by omega, by omega⟩

theorem punctum_omni_av_kernel : 28 - 12 ≤ 120 ∧ 12 + (28 - 12) + (120 - 28) = 120 := by
  exact ⟨by decide, rfl⟩

#print axioms punctum_omni_av
#print axioms punctum_omni_av_kernel
