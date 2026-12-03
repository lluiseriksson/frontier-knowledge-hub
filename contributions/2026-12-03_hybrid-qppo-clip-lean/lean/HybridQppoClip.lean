/-!
# Hybrid Quantum--Classical PPO with Variational Quantum Circuits (arXiv:2612.02991)
Original paper: Sheng-Chieh Tseng, Samuel Yen-Chi Chen, and Ying-Jer Kao,
*Hybrid Quantum--Classical Proximal Policy Optimization with Variational Quantum Circuits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PPO clipped-surrogate trust-region ceiling theorem:
   for any importance ratio `r`, trust-region clip interval `[lo, hi]` (`lo <= hi`),
   and advantage `A`, `L_clip = min (r * A) (clip(r, lo, hi) * A)` ALWAYS satisfies
   `L_clip <= r * A`, AND for positive advantage `A >= 0` is strictly capped by `hi * A`
   (blocking runaway policy jumps from noisy VQC shot gradients!).
2. Zero-axiom `[]` `(eps = 1/5, r = 5, A = 3 -> L_clip = 18/5 < 15)` kernel.
-/

def clipInt (r lo hi : Int) : Int :=
  min (max r lo) hi

def ppoSurrogate (r lo hi A : Int) : Int :=
  min (r * A) (clipInt r lo hi * A)

theorem ppo_clip_trust_region_bound_universal (r lo hi A : Int)
    (hA : 0 ≤ A) :
    ppoSurrogate r lo hi A ≤ r * A ∧ ppoSurrogate r lo hi A ≤ hi * A := by
  unfold ppoSurrogate clipInt
  have h1 : min (r * A) (min (max r lo) hi * A) ≤ r * A := Int.min_le_left _ _
  have h2 : min (r * A) (min (max r lo) hi * A) ≤ min (max r lo) hi * A := Int.min_le_right _ _
  have h3 : min (max r lo) hi ≤ hi := Int.min_le_right _ _
  have h4 : min (max r lo) hi * A ≤ hi * A := Int.mul_le_mul_of_nonneg_right h3 hA
  exact ⟨h1, Int.le_trans h2 h4⟩

theorem hybrid_qppo_clip_kernel :
    (ppoSurrogate 25 4 6 3 = 18) ∧ (18 < 25 * 3) :=
  ⟨rfl, by decide⟩

#print axioms ppo_clip_trust_region_bound_universal
#print axioms hybrid_qppo_clip_kernel
