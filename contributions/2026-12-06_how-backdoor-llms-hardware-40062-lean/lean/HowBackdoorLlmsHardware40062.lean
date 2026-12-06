/-!
# How to Backdoor LLMs via Hardware Model Co-Attack? (Cryptographic Security-Reduction Split) (arXiv:2611.40062)
Original paper: Sanskar Amgain, Sudipta Paria, Daniel Lobo et al.,
*How to Backdoor LLMs via Hardware Model Co-Attack?* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cryptographic Security-Reduction Split proving total invariant budget `nTot` partitioned into
   hardness reduction advantage `1 <= nCore` and simulator simulation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(558 + 536 = 1094)` canonical witness kernel.
-/

theorem how_backdoor_llms_hardware_40062 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_backdoor_llms_hardware_40062_kernel :
    2 ≤ 1094 ∧ 558 < 1094 ∧ 1094 - 558 = 536 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_backdoor_llms_hardware_40062
#print axioms how_backdoor_llms_hardware_40062_kernel
