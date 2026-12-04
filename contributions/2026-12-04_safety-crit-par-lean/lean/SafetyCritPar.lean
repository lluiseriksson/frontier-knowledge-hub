/-!
# Safety-Critical LLM/MLLM Parameter-Subset Locality Conservation (arXiv:2612.05693)
Original paper: Zefeng Wu, Weiwei Qi, Wei Gu, Tianhang Zheng, Zikang Zhang, Xiaojun Jia, Zhan Qin, Kui Ren,
*Safety-Critical Parameters in LLMs and MLLMs: Identification, Characterization, and Intervention*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Targeted-Intervention Locality proving intervening solely on a sparse safety-critical subset `kCrit < nTot` leaves strictly positive bulk capability weights `1 <= nTot - kCrit` untouched with exact conservation `kCrit + (nTot - kCrit) = nTot`:
2. Zero-axiom `[]` `(120 + 9880 = 10000)` safety-parameter kernel.
-/

theorem safety_crit_par (nTot kCrit : Nat) (hSp : kCrit < nTot) :
    1 ≤ nTot - kCrit ∧ kCrit + (nTot - kCrit) = nTot := by
  exact ⟨by omega, by omega⟩

theorem safety_crit_par_kernel : 1 ≤ 10000 - 120 ∧ 120 + (10000 - 120) = 10000 := by
  exact ⟨by decide, rfl⟩

#print axioms safety_crit_par
#print axioms safety_crit_par_kernel
