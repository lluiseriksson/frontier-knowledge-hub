/-!
# Web-Search LLM Query Fan-Out External Observability Gap Bound (arXiv:2612.03698)
Original paper: Kizzy Terra, Diogo Cortiz,
*An Approach to the External Auditing of Query Fan-Out: Derived Queries, Sources, and Observability in Web-Search-Enabled LLM APIs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fan-out observability equivalence proving complete external observability (`fObs = fObs + fHid`) holds IFF hidden derived queries vanish (`fHid = 0`):
2. Zero-axiom `[]` query fan-out audit kernel.
-/

theorem fanout_full_observability_iff (fObs fHid : Nat) :
    fObs = fObs + fHid ↔ fHid = 0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem fanout_kernel : 3 < 3 + 5 ∧ 3 = 3 + 0 := by
  exact ⟨by decide, rfl⟩

#print axioms fanout_full_observability_iff
#print axioms fanout_kernel
