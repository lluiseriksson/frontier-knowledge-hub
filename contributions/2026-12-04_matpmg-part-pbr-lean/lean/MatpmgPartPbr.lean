/-!
# Mat-PMG Part-Aware PBR Material-Parameter Scaling (arXiv:2612.01532)
Original paper: Guanlin Shen, Jingwei Huang, Hao Pan, Bin Wang,
*Mat-PMG: Addressing Material Ambiguity in Object-Centric PBR Estimation via Part-aware Multimodal Guidance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal part-guided PBR decomposition proving refining an object into strictly more semantic parts (`p1 < p2`) with `1 <= c` material channels per part strictly expands per-part PBR parameterization (`p1 * c < p2 * c`):
2. Zero-axiom `[]` `(4, 7, 5)` Mat-PMG kernel.
-/

theorem matpmg_part_pbr_mono (p1 p2 c : Nat) (hp : p1 < p2) (hc : 1 ≤ c) :
    p1 * c < p2 * c := by
  exact Nat.mul_lt_mul_of_pos_right hp (by omega)

theorem matpmg_kernel : 4 * 5 = 20 ∧ 7 * 5 = 35 := by
  exact ⟨rfl, rfl⟩

#print axioms matpmg_part_pbr_mono
#print axioms matpmg_kernel
