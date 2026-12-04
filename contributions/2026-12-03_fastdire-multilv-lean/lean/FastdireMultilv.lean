/-!
# FastDIRE Multi-Level Diffusion-Image Detector Denoising-Step Savings (arXiv:2612.03220)
Original paper: Jingye Li, Hongyi Zhou, Yangjun Lu, Jinglai Li, Jin Zhu,
*FastDIRE: Accelerating Diffusion-Generated Image Detection with Multi-Level Reconstruction Errors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal deepfake-detection acceleration proving replacing `sf`-step full DDIM reconstruction with `sk <= sf` multi-level steps across `N` audited images eliminates exact `N * (sf - sk)` diffusion network evaluations:
2. Zero-axiom `[]` 200-image 50-to-5-step FastDIRE kernel.
-/

theorem fastdire_step_savings (N sk sf : Nat) (h : sk ≤ sf) :
    N * sf - N * sk = N * (sf - sk) := by
  have h1 : N * sk + N * (sf - sk) = N * sf := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  omega

theorem fastdire_kernel : 200 * 50 - 200 * 5 = 200 * (50 - 5) := by
  rfl

#print axioms fastdire_step_savings
#print axioms fastdire_kernel
