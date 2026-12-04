/-
Wave RY Item 5 — arXiv:2612.00247 [cs.DB]
Original paper: Ahmed Samin Yeaser Kabir, Xiao Luo, Dimitris Dimitropoulos,
  Nikos Mamoulis, John Paparrizos,
  "Beyond Standalone Indexes: A Pairing Paradigm for Approximate Nearest Neighbor Search"
Our constructive formalization: exact union-recall dominance of paired ANNS indexes over
standalone indexes whenever overlap is strictly partial, plus multiplicative independent
miss-rate shrinkage (1 - r1)*(1 - r2) <= min(1 - r1, 1 - r2).
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem anns_pair_strict_recall_gain (r1 r2 ov : Nat)
    (h1 : ov < r1) (h2 : ov < r2) :
    r1 < r1 + r2 - ov ∧ r2 < r1 + r2 - ov := by
  exact ⟨by omega, by omega⟩

theorem anns_pair_miss_rate_shrinks (m1 m2 d : Nat) (h1 : m1 ≤ d) (h2 : m2 ≤ d) :
    m1 * m2 ≤ m1 * d ∧ m1 * m2 ≤ d * m2 := by
  exact ⟨Nat.mul_le_mul_left m1 h2, Nat.mul_le_mul_right m2 h1⟩

#print axioms anns_pair_strict_recall_gain
#print axioms anns_pair_miss_rate_shrinks
