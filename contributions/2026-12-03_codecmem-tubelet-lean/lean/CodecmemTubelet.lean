/-!
# CodecMem Motion-Compensated Tubelet Visual Memory Savings (arXiv:2612.04174)
Original paper: Liyuan Zhu, Chao Liu, Julius Berner, Tao Sun, Ying Shen, Shengyu Huang,
*Fast and Adaptive Visual Memory for Video and World Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tubelet-codec token-budget conservation proving 1 keyframe (`b`) plus `t - 1` sparse residual updates (`r <= b`) saves exact `(t - 1) * (b - r)` memory tokens relative to `t * b`:
2. Zero-axiom `[]` 64-frame CodecMem kernel.
-/

theorem codecmem_token_savings (t b r : Nat) (ht : 1 ≤ t) (hrb : r ≤ b) :
    (b + (t - 1) * r) + (t - 1) * (b - r) = t * b := by
  have h1 : (t - 1) * r + (t - 1) * (b - r) = (t - 1) * b := by
    rw [← Nat.mul_add]
    have hb : r + (b - r) = b := by omega
    rw [hb]
  have h2 : b + (t - 1) * b = t * b := by
    have h1b : 1 * b + (t - 1) * b = (1 + (t - 1)) * b := (Nat.add_mul 1 (t - 1) b).symm
    have htm : 1 + (t - 1) = t := by omega
    rw [htm, Nat.one_mul] at h1b
    exact h1b
  omega

theorem codecmem_kernel : (256 + 63 * 32) + 63 * (256 - 32) = 64 * 256 := by
  rfl

#print axioms codecmem_token_savings
#print axioms codecmem_kernel
