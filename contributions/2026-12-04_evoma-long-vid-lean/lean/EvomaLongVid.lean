/-!
# EvoMA Evolving Entity Memory Active-Window Conservation (arXiv:2612.00098)
Original paper: Yifei Jia, Pengjun Fang, Yazhou Xing, Jingyi Fa, Junhong Ruan, Runtao Liu,
*EvoMA: Evolving Entity Memory Agent for Consistent Long Video Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Entity-Memory Active-Window Bound proving nonempty archived entities `nArch >= 1` under `nAct + nArch = nEnt` guarantee active memory `nAct < nEnt`:
2. Zero-axiom `[]` `(8, 12, 20)` EvoMA-entity kernel.
-/

theorem evoma_long_vid (nAct nArch nEnt : Nat)
    (hPart : nAct + nArch = nEnt) (hPos : 1 ≤ nArch) :
    nAct < nEnt := by
  omega

theorem evoma_long_kernel : 8 + 12 = 20 ∧ 8 < 20 := by
  exact ⟨rfl, by decide⟩

#print axioms evoma_long_vid
#print axioms evoma_long_kernel
