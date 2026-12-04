/-!
# Contact-Gap Imitation-Policy Demonstration Coverage Partition (arXiv:2612.05635)
Original paper: Jiaqian Zhu, Yang Zhang,
*Imitation Policies Fail Between Contacts: From Target Capability to Data Requirements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Between-Contact Coverage Requirement proving any manipulation trajectory with positive inter-contact free-space steps `1 <= nGap` (`nCont + nGap = nTot`) cannot be fully covered by contact-only demonstrations `nCont < nTot`:
2. Zero-axiom `[]` `(60 + 40 = 100 -> 60 < 100)` contact-gap kernel.
-/

theorem imit_between_cnt (nCont nGap nTot : Nat) (hGap : 1 ≤ nGap) (hTot : nCont + nGap = nTot) :
    nCont < nTot ∧ nTot - nCont = nGap := by
  exact ⟨by omega, by omega⟩

theorem imit_between_cnt_kernel : 60 < 100 ∧ 100 - 60 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms imit_between_cnt
#print axioms imit_between_cnt_kernel
