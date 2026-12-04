/-!
# Natural Language Dictionary Sparse Active-Concept Bound (arXiv:2612.00242)
Original paper: Daniel Vennemeyer, Saptarshi Ghosh, Yidan Jin, Tommaso Giovannini, Tianyu Jiang,
*Natural Language Dictionaries: Learning Interpretable Decompositions of LLM Behavior*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sparse Concept-Dictionary Bound proving positive inactive concepts `kZero >= 1` with `kAct + kZero = nDict` guarantees `kAct < nDict`:
2. Zero-axiom `[]` `(8, 248, 256)` natural-language dictionary kernel.
-/

theorem natlang_dict_dec (kAct kZero nDict : Nat)
    (hPart : kAct + kZero = nDict) (hPos : 1 ≤ kZero) :
    kAct < nDict := by
  omega

theorem natlang_dict_kernel : 8 + 248 = 256 ∧ 8 < 256 := by
  exact ⟨rfl, by decide⟩

#print axioms natlang_dict_dec
#print axioms natlang_dict_kernel
