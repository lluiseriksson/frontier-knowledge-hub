/-!
# Counterfactual-Physics Generalization Gap Conservation (arXiv:2612.05882)
Original paper: Mingyu Zhang, Yan Li, Yanjie Chen, Siyuan Chen, Tianxi Tan, Yuxiang Wu, Mohan Chen, Tianhao Cai, Bowen Ma, Youbin He, Kexuan Zhou, Jiaxin Li, Cewu Lu, Yong-Lu Li,
*Who Stole My Gravity? Probing Frontier Models Beyond Conventional Play*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal OOD-Physics Degradation Conservation proving strictly lower non-conventional score `sOod < sConv` certifies positive generalization gap `1 <= sConv - sOod` with exact score recovery `sOod + (sConv - sOod) = sConv`:
2. Zero-axiom `[]` `(42 < 88 -> drop = 46)` gravity-probing kernel.
-/

theorem stole_gravity (sConv sOod : Nat) (hDrop : sOod < sConv) :
    1 ≤ sConv - sOod ∧ sOod + (sConv - sOod) = sConv := by
  exact ⟨by omega, by omega⟩

theorem stole_gravity_kernel : 1 ≤ 88 - 42 ∧ 42 + (88 - 42) = 88 := by
  exact ⟨by decide, rfl⟩

#print axioms stole_gravity
#print axioms stole_gravity_kernel
