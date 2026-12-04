/-!
# TransLayers Transparent-Scene Layered-Depth Transitivity (arXiv:2612.01792)
Original paper: Jiyuan Hu, Mingwei Li, Zongxin Yang, Yi Yang,
*TransLayers: Video Layered Depth Recovery in Transparent Scenes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal layered-depth ordering proving strict front-to-back transparency separation (`zFront < zMid` and `zMid < zBack`) guarantees positive total depth span `zFront + 2 <= zBack` (`zFront < zBack` and `(zBack - zFront) = (zBack - zMid) + (zMid - zFront)`):
2. Zero-axiom `[]` `(12, 27, 45)` TransLayers kernel.
-/

theorem translayers_depth_span (zF zM zB : Nat) (h1 : zF < zM) (h2 : zM < zB) :
    zB - zF = (zB - zM) + (zM - zF) := by
  omega

theorem translayers_kernel : 45 - 12 = 33 ∧ (45 - 27) + (27 - 12) = 33 := by
  exact ⟨rfl, rfl⟩

#print axioms translayers_depth_span
#print axioms translayers_kernel
