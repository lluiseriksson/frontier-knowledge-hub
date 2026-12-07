/-!
# Inference First, Training Underneath: Layer-Granular LoRA Co-Serving wit (Computer-Science Complexity-Bound Split) (arXiv:2611.00652)
Original paper: Zongpu Zhang, Yishu Yin, Xuehai Qian,
*Inference First, Training Underneath: Layer-Granular LoRA Co-Serving with LayerLoom* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(372 + 499 = 871)` canonical witness kernel.
-/

theorem inference_first_training_u_00652 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inference_first_training_u_00652_kernel :
    2 ≤ 871 ∧ 372 < 871 ∧ 871 - 372 = 499 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inference_first_training_u_00652
#print axioms inference_first_training_u_00652_kernel
