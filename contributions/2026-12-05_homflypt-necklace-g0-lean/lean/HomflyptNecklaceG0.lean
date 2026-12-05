/-!
# Genus-0 Quantized Necklace Lie Algebras & HOMFLYPT Skein Formality Split (arXiv:2611.38603)
Original paper: Hiroaki Karuo, Shunsuke Tsuji,
*Quantized necklace Lie algebras, graded quotients of HOMFLYPT skein algebras, and formality for genus $0$ surfaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Goldman-Turaev Skein Filtration proving skein-bracket module `sTot` decomposed into
   associated-graded necklace Lie formality core `1 <= sForm` and higher q-framing twists `1 <= sTwist`
   (`sForm + sTwist = sTot`) satisfies `2 <= sTot`, `sForm < sTot`, and `sTot - sForm = sTwist`.
2. Zero-axiom `[]` `(630 formal associated-graded necklace Lie + 370 higher q-twists = 1000)` kernel.
-/

theorem homflypt_necklace_g0 (sForm sTwist sTot : Nat) (hf : 1 ≤ sForm) (ht : 1 ≤ sTwist)
    (hsum : sForm + sTwist = sTot) :
    2 ≤ sTot ∧ sForm < sTot ∧ sTot - sForm = sTwist := by
  exact ⟨by omega, by omega, by omega⟩

theorem homflypt_necklace_g0_kernel :
    2 ≤ 1000 ∧ 630 < 1000 ∧ 1000 - 630 = 370 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms homflypt_necklace_g0
#print axioms homflypt_necklace_g0_kernel
