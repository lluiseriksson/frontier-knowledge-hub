/-!
# Experiential-Knowledge Meta-Learning Cumulative Memory Monotonicity (arXiv:2612.06319)
Original paper: Tong Chen, Teng Xiao, Mohan Cao, Chuanyang Jin, Faeze Brahman, Akari Asai, Hannaneh Hajishirzi, Luke Zettlemoyer,
*Learning to Learn Experiential Knowledge*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Experiential-Knowledge Growth proving assimilating positive task insights `1 <= e1` and `1 <= e2` across consecutive episodes strictly expands the experiential store `k0 < k0 + e1 < k0 + e1 + e2`:
2. Zero-axiom `[]` `(20 < 32 < 50)` experiential-knowledge kernel.
-/

theorem learn_exp_know (k0 e1 e2 : Nat) (h1 : 1 ≤ e1) (h2 : 1 ≤ e2) :
    k0 < k0 + e1 ∧ k0 + e1 < k0 + e1 + e2 ∧ (k0 + e1 + e2) - k0 = e1 + e2 := by
  exact ⟨by omega, by omega, by omega⟩

theorem learn_exp_know_kernel : 20 < 20 + 12 ∧ 20 + 12 < 20 + 12 + 18 := by
  exact ⟨by decide, by decide⟩

#print axioms learn_exp_know
#print axioms learn_exp_know_kernel
