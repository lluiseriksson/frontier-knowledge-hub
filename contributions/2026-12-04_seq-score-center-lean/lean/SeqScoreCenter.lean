/-!
# Off-Policy LLM RL Sequence-Level Score-Centering Exact Zero-Sum Identity (arXiv:2612.02448)
Original paper: Ruixiang Zhang,
*Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal score-centering invariance proving for any pair of sequence rewards `(r1, r2)` with exact mean `m` (`r1 + r2 = 2 * m`), centered advantages sum identically to zero (`(r1 - m) + (r2 - m) = 0`) and remain invariant under uniform reward shifts `c` (`(r1 + c) - (m + c) = r1 - m`) on `Int`:
2. Zero-axiom `[]` `(14, 26, mean=20)` score-centering kernel.
-/

theorem seq_score_center_zero_sum (r1 r2 m c : Int) (hm : r1 + r2 = 2 * m) :
    (r1 - m) + (r2 - m) = 0 ∧ (r1 + c) - (m + c) = r1 - m := by
  exact ⟨by omega, by omega⟩

theorem seq_score_center_kernel : ((14 : Int) - 20) + (26 - 20) = 0 := by
  rfl

#print axioms seq_score_center_zero_sum
#print axioms seq_score_center_kernel
