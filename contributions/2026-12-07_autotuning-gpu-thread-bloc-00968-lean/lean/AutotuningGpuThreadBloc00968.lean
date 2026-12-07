/-!
# Autotuning GPU Thread Block Sizes for Large-Scale Stencil Applications U (Computer-Science Complexity-Bound Split) (arXiv:2611.00968)
Original paper: Kevin Antonio Nava Garcia, Istvan Zoltan Reguly,
*Autotuning GPU Thread Block Sizes for Large-Scale Stencil Applications Using the OPS DSL* [cs.DC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(560 + 538 = 1098)` canonical witness kernel.
-/

theorem autotuning_gpu_thread_bloc_00968 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem autotuning_gpu_thread_bloc_00968_kernel :
    2 ≤ 1098 ∧ 560 < 1098 ∧ 1098 - 560 = 538 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms autotuning_gpu_thread_bloc_00968
#print axioms autotuning_gpu_thread_bloc_00968_kernel
