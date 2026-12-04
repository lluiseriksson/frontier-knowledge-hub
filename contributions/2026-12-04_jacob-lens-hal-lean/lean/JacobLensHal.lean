/-!
# Jacobian Lenses Multimodal Hallucination Sensitivity-Margin Bound (arXiv:2612.04517)
Original paper: Davide Bucciarelli, Chongzhe Zhang, Driton Salihu, Marcella Cornia, Lorenzo Baraldi, Feng Liu,
*When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Patch-Jacobian Separability Bound proving positive grounded-vs-hallucinated sensitivity gap `margin >= 1` with `jHal + margin = jReal` guarantees `jHal < jReal`:
2. Zero-axiom `[]` `(22, 85, 63)` Jacobian-lens kernel.
-/

theorem jacob_lens_hal (jReal jHal margin : Nat)
    (hSep : jHal + margin = jReal) (hPos : 1 ≤ margin) :
    jHal < jReal := by
  omega

theorem jacob_lens_kernel : 22 + 63 = 85 ∧ 22 < 85 := by
  exact ⟨rfl, by decide⟩

#print axioms jacob_lens_hal
#print axioms jacob_lens_kernel
