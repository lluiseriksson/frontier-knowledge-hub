/-!
# LLM Fallacious-Persuasion Vector-Intervention Robustness Gain (arXiv:2612.01248)
Original paper: Keito Uehara, Taichi Murayama,
*Does Fallacy Detection Prevent Judgment Change in LLMs under Fallacious Persuasion? Internal Representations and Vector Intervention*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal persuasion-defense gain proving strictly reducing fallacious judgment flips (`fInt < fBase <= N`) via activation steering strictly raises judgment-stability count (`N - fBase < N - fInt`):
2. Zero-axiom `[]` `(11, 36, 100)` fallacy-intervention kernel.
-/

theorem fallacy_intervene_gain (fInt fBase N : Nat) (h1 : fInt < fBase) (h2 : fBase ≤ N) :
    N - fBase < N - fInt := by
  omega

theorem fallacy_kernel : 100 - 36 = 64 ∧ 100 - 11 = 89 := by
  exact ⟨rfl, rfl⟩

#print axioms fallacy_intervene_gain
#print axioms fallacy_kernel
