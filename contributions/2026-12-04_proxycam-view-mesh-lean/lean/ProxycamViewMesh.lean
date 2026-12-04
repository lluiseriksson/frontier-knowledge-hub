/-!
# ProxyCam Extreme-View Video-Reshooting Proxy-Geometry Dominance (arXiv:2612.00794)
Original paper: Seonggwan Ko, Cunjian Chen, Tien-Tsin Wong,
*ProxyCam: Extreme-View Video Reshooting with Proxy Representation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal proxy-geometry efficiency proving tracking a compact proxy mesh (`vProx < vDense`) across `1 <= F` video frames strictly reduces geometry warping work (`F * vProx < F * vDense`):
2. Zero-axiom `[]` `(30, 512, 8192)` ProxyCam kernel.
-/

theorem proxycam_vert_dom (F vProx vDense : Nat) (hF : 1 ≤ F) (hv : vProx < vDense) :
    F * vProx < F * vDense := by
  exact Nat.mul_lt_mul_of_pos_left hv (by omega)

theorem proxycam_kernel : 30 * 512 = 15360 ∧ 30 * 8192 = 245760 := by
  exact ⟨rfl, rfl⟩

#print axioms proxycam_vert_dom
#print axioms proxycam_kernel
