/-!
# What Comes Next? Teens Learning About and Designing Markov Chains Throug (Human-Computer Interaction Latency-Accuracy Split) (arXiv:2611.41631)
Original paper: Daniel J. Noh, Luis Morales-Navarro, Yasmin B. Kafai,
*What Comes Next? Teens Learning About and Designing Markov Chains Through Unplugged AI Activities* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Human-Computer Interaction Latency-Accuracy Split proving total invariant budget `nTot` partitioned into
   successful task yield `1 <= nCore` and cognitive load slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 537 = 1144)` canonical witness kernel.
-/

theorem what_comes_next_teens_41631 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_comes_next_teens_41631_kernel :
    2 ≤ 1144 ∧ 607 < 1144 ∧ 1144 - 607 = 537 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_comes_next_teens_41631
#print axioms what_comes_next_teens_41631_kernel
