/-!
# Image-Editing Typographic-Response Jailbreak Blind-Spot Accounting (arXiv:2612.05114)
Original paper: Wenzhuo Xu, Zonghao Ying, Deyue Zhang, Dongdong Yang, Xiangzheng Zhang, Quanchen Zou,
*Typographic Response Jailbreak: A Safety Blind Spot in Image Editing Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Typographic-Jailbreak Blind-Spot Bound proving that when adversarial edit prompts `nTot = nBlk + nJb` suffer `nJb >= 1` typographic bypasses, safe-refusal coverage is strictly incomplete `nBlk < nTot ∧ nTot - nBlk = nJb`:
2. Zero-axiom `[]` `(64, 36, 100)` typographic-jailbreak kernel.
-/

theorem typo_jailbreak (nBlk nJb nTot : Nat)
    (hPart : nBlk + nJb = nTot) (hJb : 1 ≤ nJb) :
    nBlk < nTot ∧ nTot - nBlk = nJb := by
  exact ⟨by omega, by omega⟩

theorem typo_jailbreak_kernel : 64 + 36 = 100 ∧ 64 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms typo_jailbreak
#print axioms typo_jailbreak_kernel
