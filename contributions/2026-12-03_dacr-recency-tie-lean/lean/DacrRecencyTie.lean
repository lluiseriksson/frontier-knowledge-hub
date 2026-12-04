/-!
# D-ACR Long-Term Conversational Memory Recency-Weighted Tie-Breaking Law (arXiv:2612.01976)
Original paper: Nayoung Choi, Jonathan Zhang, Jinho D. Choi,
*D-ACR: Dialogue-Aware Context Retrieval for Long-Term Conversational Memory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal recency tie-breaking theorem proving at equal semantic relevance `s`, positive recency weight `0 < b` strictly favors more recent dialogue turns (`rOld < rNew => a*s + b*rOld < a*s + b*rNew`):
2. Zero-axiom `[]` D-ACR retrieval kernel.
-/

theorem dacr_recency_breaks_ties (a b s rOld rNew : Nat) (hb : 0 < b) (hr : rOld < rNew) :
    a * s + b * rOld < a * s + b * rNew := by
  have h1 : b * rOld < b * rNew := Nat.mul_lt_mul_of_pos_left hr hb
  omega

theorem dacr_kernel : 10 * 8 + 3 * 2 < 10 * 8 + 3 * 7 := by
  decide

#print axioms dacr_recency_breaks_ties
#print axioms dacr_kernel
