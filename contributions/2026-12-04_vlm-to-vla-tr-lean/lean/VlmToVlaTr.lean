/-!
# VLM-to-VLA Perception-Grounding Transfer Convex Envelope (arXiv:2612.05699)
Original paper: Pengyu Yan, Yichen Zhu, Kaixuan Wang, Zecong Tang, Shaojia Xing, Yechi Liu, Haoran Li, Lingyi Meng, Songkai Cheng, Tianjian Gao, Bolin Zhang, Ping Luo, Yu Zhang,
*What Transfers to Action: Linking VLM Capabilities to VLA Performance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Capability Transfer Bound proving weighted perception (`wp * sp`) and spatial-grounding (`wg * sg`) transfer scores lie inside `[(wp + wg) * min sp sg, (wp + wg) * max sp sg]`:
2. Zero-axiom `[]` `(100*72 <= 60*84 + 40*72 <= 100*84)` VLM-to-VLA kernel.
-/

theorem vlm_to_vla_tr (wp wg sp sg : Nat) :
    (wp + wg) * min sp sg ≤ wp * sp + wg * sg ∧
    wp * sp + wg * sg ≤ (wp + wg) * max sp sg := by
  have hL1 : wp * min sp sg ≤ wp * sp := Nat.mul_le_mul_left wp (by omega)
  have hL2 : wg * min sp sg ≤ wg * sg := Nat.mul_le_mul_left wg (by omega)
  have hU1 : wp * sp ≤ wp * max sp sg := Nat.mul_le_mul_left wp (by omega)
  have hU2 : wg * sg ≤ wg * max sp sg := Nat.mul_le_mul_left wg (by omega)
  have hD1 : (wp + wg) * min sp sg = wp * min sp sg + wg * min sp sg := Nat.add_mul wp wg _
  have hD2 : (wp + wg) * max sp sg = wp * max sp sg + wg * max sp sg := Nat.add_mul wp wg _
  exact ⟨by omega, by omega⟩

theorem vlm_to_vla_tr_kernel :
    (60 + 40) * min 84 72 ≤ 60 * 84 + 40 * 72 ∧
    60 * 84 + 40 * 72 ≤ (60 + 40) * max 84 72 := by
  exact ⟨by decide, by decide⟩

#print axioms vlm_to_vla_tr
#print axioms vlm_to_vla_tr_kernel
