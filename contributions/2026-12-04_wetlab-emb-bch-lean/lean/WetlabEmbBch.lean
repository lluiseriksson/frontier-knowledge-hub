/-!
# Embodied Wet-Lab Reagent Aliquot-Dispensing Volume Conservation (arXiv:2612.05836)
Original paper: Xing Gao, Jiantong Chen, Zihou Zhu, Yude Zou, Xinyu Li, Yifei Yao, et al.,
*Beyond Motion Execution: Benchmarking Embodied Agents on Wet-Lab Operations and Procedures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Wet-Lab Mass-Balance Conservation proving dispensing `k` plate wells of aliquot volume `v` from stock `V` (`k * v <= V`) conserves total reagent `k * v + (V - k * v) = V` and permits one extra well whenever `v <= V - k * v`:
2. Zero-axiom `[]` `(12 * 50 + 400 = 1000 uL)` wet-lab kernel.
-/

theorem wetlab_emb_bch (V k v : Nat) (hCap : k * v ≤ V) :
    k * v + (V - k * v) = V ∧ (v ≤ V - k * v → (k + 1) * v ≤ V) := by
  refine ⟨by omega, ?_⟩
  intro hNext
  have hExp : (k + 1) * v = k * v + v := by rw [Nat.add_mul, Nat.one_mul]
  omega

theorem wetlab_emb_bch_kernel : 12 * 50 + (1000 - 12 * 50) = 1000 ∧ (12 + 1) * 50 ≤ 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms wetlab_emb_bch
#print axioms wetlab_emb_bch_kernel
