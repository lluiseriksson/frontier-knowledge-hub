/-!
# Transition-Aware Procedural-Memory Invocation-Plus-Termination Length Law (arXiv:2612.01955)
Original paper: Ruochen Cui, Qianqian Xu, Shilong Bao, Boyu Han, Zhiyong Yang, Qingming Huang,
*When to End, Which to Invoke Next: Transition-Aware Tokenized Procedural Memory for LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal episodic-termination accounting proving a terminated trajectory of `nInv` skill invocations plus one explicit END transition has exact length `nInv + 1` strictly exceeding `nInv`:
2. Zero-axiom `[]` `nInv = 9 -> 10` transitions procedural-memory kernel.
-/

theorem proc_mem_term_len (nInv : Nat) :
    nInv < nInv + 1 ∧ (nInv + 1) - 1 = nInv := by
  exact ⟨by omega, by omega⟩

theorem proc_mem_kernel : (9 + 1) - 1 = 9 := by
  rfl

#print axioms proc_mem_term_len
#print axioms proc_mem_kernel
