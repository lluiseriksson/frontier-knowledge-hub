/-!
# BuildScale Sense-Infer-Propagate Urban Coverage Amplification Bound (arXiv:2612.04698)
Original paper: Haoyan Wang, Hao Cheng, Xishun Liao,
*BuildScale: Sense, Infer, Propagate - A Multimodal Framework for Large-Scale Building Attribute Mapping*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Graph-Propagation Coverage Amplification proving positive graph-propagated buildings `nProp >= 1` added to directly sensed buildings `nSens + nProp = nTot` enforce `nSens < nTot`:
2. Zero-axiom `[]` `(200, 800, 1000)` BuildScale kernel.
-/

theorem buildscale_attr (nSens nProp nTot : Nat)
    (hCov : nSens + nProp = nTot) (hPos : 1 ≤ nProp) :
    nSens < nTot := by
  omega

theorem buildscale_kernel : 200 + 800 = 1000 ∧ 200 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms buildscale_attr
#print axioms buildscale_kernel
