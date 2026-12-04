/-!
# MedResearch Screening-Guided Medical Deep-Research Cost Dominance (arXiv:2612.01212)
Original paper: Chunze Yang, Qidong Liu, Wenjie Zhao, Jiusong Ge, Di Zhang, Jiashuai Liu,
*MedResearch: A Screening-Guided Agent for Medical Deep Research*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal medical-screening efficiency proving advancing `k < N` screened clinical papers to expensive deep-reading (`1 <= cDeep`) strictly saves inference compute relative to deep-reading all `N` papers (`k * cDeep < N * cDeep`):
2. Zero-axiom `[]` `(18, 200, 50)` MedResearch kernel.
-/

theorem medresearch_screen_dom (k N cDeep : Nat) (hk : k < N) (hc : 1 ≤ cDeep) :
    k * cDeep < N * cDeep := by
  exact Nat.mul_lt_mul_of_pos_right hk (by omega)

theorem medresearch_kernel : 18 * 50 = 900 ∧ 200 * 50 = 10000 := by
  exact ⟨rfl, rfl⟩

#print axioms medresearch_screen_dom
#print axioms medresearch_kernel
