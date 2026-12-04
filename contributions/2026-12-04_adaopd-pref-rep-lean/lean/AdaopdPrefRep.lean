/-!
# AdaOPD Multi-Turn Prefix-Replay Compute Savings Bound (arXiv:2612.00078)
Original paper: Xiaolin Zhou, Jinbo Liu, Zheng Luo, Xiyang Hu,
*AdaOPD: Multi-Turn Adaptive On-Policy Distillation of LLM Agents with Prefix Replay*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Prefix-Replay Token Savings proving positive cached prefix tokens `nPref >= 1` under `nSuf + nPref = nFull` guarantee suffix generation strictly below full rollout `nSuf < nFull`:
2. Zero-axiom `[]` `(384, 640, 1024)` AdaOPD kernel.
-/

theorem adaopd_pref_rep (nSuf nPref nFull : Nat)
    (hPart : nSuf + nPref = nFull) (hPos : 1 ≤ nPref) :
    nSuf < nFull := by
  omega

theorem adaopd_pref_kernel : 384 + 640 = 1024 ∧ 384 < 1024 := by
  exact ⟨rfl, by decide⟩

#print axioms adaopd_pref_rep
#print axioms adaopd_pref_kernel
