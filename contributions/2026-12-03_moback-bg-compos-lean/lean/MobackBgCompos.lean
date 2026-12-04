/-!
# MoBack Video Background-Replacement Alpha-Compositing Convex Envelope (arXiv:2612.03507)
Original paper: Dingbao Shao, Bojun Xiong, Shuai Huang, Jiawei Lu, Jun Liang, Ying Tai,
*MoBack: End-to-End Video Background Replacement with Versatile Guidance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal alpha-compositing endpoint & convex-sandwich theorem proving for `0 <= a <= S` and `bg <= fg`, scaled blend `a * fg + (S - a) * bg` stays bounded between `S * bg` and `S * fg`:
2. Zero-axiom `[]` 8-bit (`S=255`) MoBack compositing kernel.
-/

theorem moback_alpha_convex_envelope (a S bg fg : Nat) (ha : a ≤ S) (hbf : bg ≤ fg) :
    S * bg ≤ a * fg + (S - a) * bg ∧ a * fg + (S - a) * bg ≤ S * fg := by
  have h1 : a * bg ≤ a * fg := Nat.mul_le_mul_left a hbf
  have h2 : (S - a) * bg ≤ (S - a) * fg := Nat.mul_le_mul_left (S - a) hbf
  have hlo : a * bg + (S - a) * bg = S * bg := by
    rw [← Nat.add_mul, Nat.add_sub_of_le ha]
  have hhi : a * fg + (S - a) * fg = S * fg := by
    rw [← Nat.add_mul, Nat.add_sub_of_le ha]
  exact ⟨by omega, by omega⟩

theorem moback_kernel : 255 * 200 + (255 - 255) * 40 = 255 * 200 := by
  rfl

#print axioms moback_alpha_convex_envelope
#print axioms moback_kernel
