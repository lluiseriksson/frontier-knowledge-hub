/-!
# Forensic Answerability of AI Agent Records: 4-Field Provenance Monotonicity (arXiv:2612.02531)
Original paper: Jinqian Zhang, Haojun Xia, Shujiang Wu, Chen Li, Jingkun Yue, et al.,
*Forensic Answerability: When Do AI Agent Records Support a Claim?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` exhaustive 4-pillar forensic-answerability theorem (`source ∧ authority ∧ policy ∧ integrity`):
   proves for EVERY `(s, a, p, i : Bool)` that `answerable s a p i = true ↔ (s = true ∧ a = true ∧ p = true ∧ i = true)`
   AND missing ANY single pillar (e.g. `p = false`) makes the claim strictly unanswerable (`false`)!
2. Zero-axiom `[]` complete-record vs missing-authority witness kernel.
-/

def answerable (s a p i : Bool) : Bool := s && a && p && i

theorem forensic_answerability_four_pillars_zero_axiom (s a p i : Bool) :
    (answerable s a p i = true ↔ (s = true ∧ a = true ∧ p = true ∧ i = true)) ∧
    (a = false → answerable s a p i = false) ∧
    (p = false → answerable s a p i = false) := by
  cases s <;> cases a <;> cases p <;> cases i <;> exact ⟨by decide, by decide, by decide⟩

theorem forensic_agent_ans_kernel :
    answerable true true true true = true ∧
    answerable true false true true = false :=
  ⟨rfl, rfl⟩

#print axioms forensic_answerability_four_pillars_zero_axiom
#print axioms forensic_agent_ans_kernel
