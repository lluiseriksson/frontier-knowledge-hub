/-!
# CARE-VLA Context-Aware Experience-Retrieval Top-k Memory-Budget Bound (arXiv:2612.05148)
Original paper: Wei Wang, Lei Jia, Yang Luo, Jingyu Sun, Wentao Bu, EreJin, Guang Dai, Jingdong Wang, Mengmeng Wang,
*CARE-VLA: Context-Aware Retrieval of Execution Experience for Agentic VLA Planning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Top-k Experience-Retrieval Bound proving selecting `kRet` context-matched executions while pruning `kSkip >= 1` irrelevant traces (`kRet + kSkip = nBank`) strictly shrinks planning prompt tokens `kRet * tTrace < nBank * tTrace` for `tTrace >= 1`:
2. Zero-axiom `[]` `(kRet = 5, kSkip = 95, nBank = 100, tTrace = 64)` CARE-VLA kernel.
-/

theorem care_vla_ret (kRet kSkip nBank tTrace : Nat)
    (hPart : kRet + kSkip = nBank) (hSkip : 1 ≤ kSkip) (hT : 1 ≤ tTrace) :
    kRet < nBank ∧ kRet * tTrace < nBank * tTrace := by
  have hLt : kRet < nBank := by omega
  have hMul : kRet * tTrace < nBank * tTrace := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem care_vla_kernel : 5 + 95 = 100 ∧ 5 * 64 < 100 * 64 := by
  exact ⟨rfl, by decide⟩

#print axioms care_vla_ret
#print axioms care_vla_kernel
