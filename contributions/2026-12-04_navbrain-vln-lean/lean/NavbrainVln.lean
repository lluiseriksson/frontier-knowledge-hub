/-!
# NavBrain-VLN Success-Weighted-Path-Length Efficiency Monotonicity (arXiv:2612.05398)
Original paper: Yunjie Wang, Jiahui Yang, Jinglong Wang, Jiawei He, Zhiyang Zhang, Tingde Liu, Yanhao Zhang, Cong Ma, Yadong Wang, Haiguang Yang, Ronghui Zhang, Dong Liu,
*NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal VLN Path-Efficiency Monotonicity proving that shortening executed navigation path `lOpt <= lNew <= lOld` strictly or monotonically improves rational SPL ratio via cross-multiplication `lOpt * lNew <= lOpt * lOld` and reduces detour overhead `lNew - lOpt <= lOld - lOpt`:
2. Zero-axiom `[]` `(lOpt = 10, lNew = 12, lOld = 18)` NavBrain-VLN kernel.
-/

theorem navbrain_vln (lOpt lNew lOld : Nat)
    (hOpt : lOpt ≤ lNew) (hImp : lNew ≤ lOld) :
    lOpt * lNew ≤ lOpt * lOld ∧ lNew - lOpt ≤ lOld - lOpt := by
  exact ⟨Nat.mul_le_mul_left lOpt hImp, by omega⟩

theorem navbrain_kernel : 10 * 12 ≤ 10 * 18 ∧ 12 - 10 ≤ 18 - 10 := by
  exact ⟨by decide, by decide⟩

#print axioms navbrain_vln
#print axioms navbrain_kernel
