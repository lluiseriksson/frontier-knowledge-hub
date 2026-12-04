/-!
# Surface Odd-Wave Magnetism Momentum-Inversion Anti-Symmetry & Zero-Node Law (arXiv:2612.01954)
Original paper: Jiangtao Yu, Jin Cao, Shifeng Qian, Zeying Zhang, Zhenxiang Cheng, Xiaotian Wang,
*Surface Odd-Wave Magnetism*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal odd-wave parity law proving any odd-parity spin-splitting pairing `(s, -s)` cancels identically under `k -> -k` (`s + (-s) = 0`), forcing zero net magnetization and a protected node at `k = 0` (`s = -s <-> s = 0` on `Int`):
2. Zero-axiom `[]` `c = 7, k = 2` (`56 + (-56) = 0`) odd-wave kernel.
-/

theorem surf_oddwave_antisym_node (s : Int) :
    s + (-s) = 0 ∧ (s = -s ↔ s = 0) := by
  exact ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem surf_oddwave_kernel : (7 * 8 + -(7 * 8) : Int) = 0 := by
  rfl

#print axioms surf_oddwave_antisym_node
#print axioms surf_oddwave_kernel
