/-!
# Classifier-Free Guidance Affine Extrapolation Endpoint & Monotonicity Identity (arXiv:2612.05170)
Original paper: Nicolas Zilberstetin, Kuldeep Purohit, Mojtaba Sahraee-Ardakan, Yuyang Hu, Hossein Talebi, Peyman Milanfar, Mauricio Delbracio,
*A Geometric Analysis of Density and Amplitude Coupling in Classifier-Free Guidance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CFG Affine Endpoint & Amplification Identity proving `cfgScore su sc w = su + w * (sc - su)` recovers `su` at `w = 0`, `sc` at `w = 1`, and is monotonically amplified for `su <= sc` and `w1 <= w2`:
2. Zero-axiom `[]` `(su = 10, sc = 14, w = 3)` CFG amplitude kernel.
-/

def cfgScore (su sc w : Int) : Int :=
  su + w * (sc - su)

theorem cfg_dens_amp (su sc w1 w2 : Int) (hDir : su ≤ sc) (hW : w1 ≤ w2) :
    cfgScore su sc 0 = su ∧
    cfgScore su sc 1 = sc ∧
    cfgScore su sc w1 ≤ cfgScore su sc w2 := by
  have hDiff : 0 ≤ sc - su := by omega
  have hStep : 0 ≤ (w2 - w1) * (sc - su) := Int.mul_nonneg (by omega) hDiff
  have hExp : (w2 - w1) * (sc - su) = w2 * (sc - su) - w1 * (sc - su) := Int.sub_mul w2 w1 (sc - su)
  refine ⟨by simp [cfgScore], by dsimp [cfgScore]; omega, ?_⟩
  dsimp [cfgScore]
  omega

theorem cfg_dens_kernel : cfgScore 10 14 0 = 10 ∧ cfgScore 10 14 1 = 14 ∧ cfgScore 10 14 3 = 22 := by
  exact ⟨rfl, rfl, rfl⟩

#print axioms cfg_dens_amp
#print axioms cfg_dens_kernel
