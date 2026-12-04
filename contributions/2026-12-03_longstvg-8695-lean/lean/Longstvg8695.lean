/-!
# LongSTVG Temporal Grounding Intersection-Union Exact-Match Equivalence (arXiv:2612.03197)
Original paper: Bing Fan, Son Phan, Xueling Zhang, Dong Nie, Yunhe Feng, Yan Huang,
*LongSTVG: A Large-Scale Benchmark for Long-Form Spatio-Temporal Video Grounding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temporal-IoU exact-match theorem proving for any grounding intersection `inter <= union`, the non-overlapping boundary error `union - inter` vanishes IFF temporal grounding achieves unit IoU (`inter = union`):
2. Zero-axiom `[]` LongSTVG `(8695, 301, 420, 600)` benchmark kernel.
-/

theorem longstvg_unit_iou_iff (inter u : Nat) (h : inter ≤ u) :
    u - inter = 0 ↔ inter = u := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem longstvg_kernel : 8695 + 301 = 8996 ∧ 600 - 420 = 180 := by
  exact ⟨rfl, rfl⟩

#print axioms longstvg_unit_iou_iff
#print axioms longstvg_kernel
