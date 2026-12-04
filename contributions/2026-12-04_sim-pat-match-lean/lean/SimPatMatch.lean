/-!
# Simulated-Patient Safety-Critical Matching Cascade Leakage Bound (arXiv:2612.05991)
Original paper: Faaz Khan Mohammad, Sanket Salvi,
*Testing a Safety-Critical Matching Component of an LLM-Based Simulated Patient: Blind Test Sets, Overfitted Cut-offs and a Cascade*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Stage Safety-Cascade Telescoping proving stage-1 screening (`n1 <= n0`) followed by stage-2 verification (`n2 <= n1`) enforces final leakage bound `n2 <= n0` with exact cumulative interceptions `(n0 - n1) + (n1 - n2) = n0 - n2`:
2. Zero-axiom `[]` `(200 -> 35 -> 6, intercepted = 194)` safety-cascade kernel.
-/

theorem sim_pat_match (n0 n1 n2 : Nat) (h1 : n1 ≤ n0) (h2 : n2 ≤ n1) :
    n2 ≤ n0 ∧ (n0 - n1) + (n1 - n2) = n0 - n2 := by
  exact ⟨by omega, by omega⟩

theorem sim_pat_match_kernel : 6 ≤ 200 ∧ (200 - 35) + (35 - 6) = 200 - 6 := by
  exact ⟨by decide, rfl⟩

#print axioms sim_pat_match
#print axioms sim_pat_match_kernel
