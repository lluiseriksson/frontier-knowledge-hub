/-!
# HybridRSC Compact Gated CNN-Attention Convex Fusion Bound (arXiv:2612.01231)
Original paper: Jinbo Lv, Junzhi Zhang, Chengkun He, Ruihai Ma, Dongsheng Sun, Yan Wu,
*HybridRSC: Compact Gated CNN-Attention Networks for Fine-Grained Road Surface Classification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal gated-fusion convex bound proving mixing CNN feature `a <= U` and attention feature `b <= U` with gate `g <= G` stays bounded by `G * U` (`g * a + (G - g) * b <= G * U`):
2. Zero-axiom `[]` `(5, 8, 12, 10, 12)` HybridRSC kernel.
-/

theorem hybridrsc_gate_ub (g G a b U : Nat) (hg : g ≤ G) (ha : a ≤ U) (hb : b ≤ U) :
    g * a + (G - g) * b ≤ G * U := by
  have h1 : g * a ≤ g * U := Nat.mul_le_mul_left g ha
  have h2 : (G - g) * b ≤ (G - g) * U := Nat.mul_le_mul_left (G - g) hb
  have h3 : g * U + (G - g) * U = G * U := by
    rw [← Nat.add_mul]
    have hsum : g + (G - g) = G := by omega
    rw [hsum]
  omega

theorem hybridrsc_kernel : 5 * 12 + (8 - 5) * 10 = 90 ∧ 8 * 12 = 96 := by
  exact ⟨rfl, rfl⟩

#print axioms hybridrsc_gate_ub
#print axioms hybridrsc_kernel
