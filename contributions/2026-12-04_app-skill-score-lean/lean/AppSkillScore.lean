/-!
# Application-Specific Skill-Score Normalization Headroom Bound (arXiv:2612.00085)
Original paper: Sébastien Piérard, Adrien Deliège, Anaïs Halin, Anthony Cioppa, Marc Van Droogenbroeck,
*Skill Scores Tailored to Application-Specific Preferences*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal skill-score numerator-denominator bound proving any model beating baseline without exceeding perfect score (`sBase < sMod <= sPerf`) satisfies positive skill gain (`1 <= sMod - sBase`) bounded by total headroom (`sMod - sBase <= sPerf - sBase`):
2. Zero-axiom `[]` `(50, 84, 100)` skill-score kernel.
-/

theorem app_skill_score_bounds (sBase sMod sPerf : Nat) (h1 : sBase < sMod) (h2 : sMod ≤ sPerf) :
    1 ≤ sMod - sBase ∧ sMod - sBase ≤ sPerf - sBase := by
  exact ⟨by omega, by omega⟩

theorem app_skill_score_kernel : 84 - 50 ≤ 100 - 50 := by
  decide

#print axioms app_skill_score_bounds
#print axioms app_skill_score_kernel
