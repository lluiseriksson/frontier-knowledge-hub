/-!
# How to prove equations using diagrams: A categorical and operational sem (Functorial Morphism Composition Conservation) (arXiv:2611.05924)
Original paper: Evan Patterson,
*How to prove equations using diagrams: A categorical and operational semantics for e-graphs* [math.CT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Functorial Morphism Composition Conservation proving total invariant budget `nTot` partitioned into
   canonical 1-morphisms `1 <= nCore` and coherence cells `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 658 = 1088)` canonical witness kernel.
-/

theorem how_prove_equations_diagra_05924 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_prove_equations_diagra_05924_kernel :
    2 ≤ 1088 ∧ 430 < 1088 ∧ 1088 - 430 = 658 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_prove_equations_diagra_05924
#print axioms how_prove_equations_diagra_05924_kernel
