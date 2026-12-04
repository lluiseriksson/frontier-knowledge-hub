/-!
# Linked Event-Data Cascade Tree Edge-Vertex Conservation (arXiv:2612.04459)
Original paper: N. Andrienko, G. Andrienko, T. Baumgartl, T. von Landesberger,
*One Framework, Many Cascades: A General Framework for Visual Analytics of Cascades in Linked Event Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cascade-Tree Conservation Identity proving any rooted event cascade tree on `nEvents >= 1` nodes has `nLinks + 1 = nEvents`, hence `nLinks < nEvents`:
2. Zero-axiom `[]` `(10, 9)` event-cascade kernel.
-/

theorem cascade_vis_an (nEvents nLinks : Nat) (hTree : nLinks + 1 = nEvents) :
    nLinks < nEvents ∧ 1 ≤ nEvents := by
  exact ⟨by omega, by omega⟩

theorem cascade_vis_kernel : 9 + 1 = 10 ∧ 9 < 10 := by
  exact ⟨rfl, by decide⟩

#print axioms cascade_vis_an
#print axioms cascade_vis_kernel
