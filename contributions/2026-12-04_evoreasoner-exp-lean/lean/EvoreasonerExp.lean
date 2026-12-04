/-!
# EvoReasoner Recursive-Reasoning Sparse Expert-Routing Compute Bound (arXiv:2612.04990)
Original paper: Haowen Chen, Han Li, Junyu Zhong, Guozhang Chen,
*EvoReasoner: Geometry Guided Expert Specialization for Recursive Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sparse-Expert Recursion Savings proving activating `kAct` experts (`kAct + kSkip = nExp`, `1 <= kSkip`) across `dRec >= 1` recursion depths strictly saves compute `dRec * kAct < dRec * nExp`:
2. Zero-axiom `[]` `(kAct = 2, kSkip = 6, nExp = 8, dRec = 4)` EvoReasoner kernel.
-/

theorem evoreasoner_exp (kAct kSkip nExp dRec : Nat)
    (hPart : kAct + kSkip = nExp) (hSkip : 1 ≤ kSkip) (hD : 1 ≤ dRec) :
    kAct < nExp ∧ dRec * kAct < dRec * nExp := by
  have hLt : kAct < nExp := by omega
  have hMul : dRec * kAct < dRec * nExp := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem evoreasoner_kernel : 2 + 6 = 8 ∧ 4 * 2 < 4 * 8 := by
  exact ⟨rfl, by decide⟩

#print axioms evoreasoner_exp
#print axioms evoreasoner_kernel
