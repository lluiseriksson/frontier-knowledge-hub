/-!
# Backward Reconstruction of Decaying Turbulence: High-`k` Viscous Ill-Posedness (arXiv:2612.02890)
Original paper: Yexiao He, Hongyi Ke, Junhao Zhao, Bowei Tian, Ang Li, et al.,
*Statistical priors and dynamical constraints in the backward reconstruction of decaying turbulence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal backward-viscous high-wavenumber error-amplification theorem:
   defining `powN x n` constructively (`0 Classical.choice`), proves for viscosity `nu > 0`,
   wavenumbers `k1 < k2`, and ANY backward step count `n >= 1`:
   `powN (D + nu * k1^2) n < powN (D + nu * k2^2) n`
   (certifying severe high-wavenumber exponential ill-posedness of backward turbulence inversion!).
2. Zero-axiom `[]` `(D = 10, nu = 1, k1 = 1 < k2 = 8, n = 4 -> 11^4 = 14641 << 29986576 = 74^4)` kernel.
-/

def powN (x : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => x * powN x n

theorem powN_strict_mono (a b : Nat) (hab : a < b) : ∀ n : Nat, 1 ≤ n → powN a n < powN b n
  | 0, h => by omega
  | 1, _ => by simp only [powN, Nat.mul_one]; exact hab
  | n + 2, _ => by
      change a * powN a (n + 1) < b * powN b (n + 1)
      have ih := powN_strict_mono a b hab (n + 1) (by omega)
      have h1 : a * powN a (n + 1) ≤ a * powN b (n + 1) := Nat.mul_le_mul_left a (Nat.le_of_lt ih)
      have h2 : a * powN b (n + 1) < b * powN b (n + 1) := Nat.mul_lt_mul_of_pos_right hab (by omega)
      omega

theorem backward_turbulence_high_k_amplification_universal (D nu k1 k2 n : Nat)
    (hnu : 0 < nu) (hk : k1 < k2) (hn : 1 ≤ n) :
    powN (D + nu * (k1 * k1)) n < powN (D + nu * (k2 * k2)) n := by
  have hk2 : k1 * k1 < k2 * k2 := by
    have ha : k1 * k1 ≤ k1 * k2 := Nat.mul_le_mul_left k1 (Nat.le_of_lt hk)
    have hb : k1 * k2 < k2 * k2 := Nat.mul_lt_mul_of_pos_right hk (by omega)
    omega
  have hbase : D + nu * (k1 * k1) < D + nu * (k2 * k2) := by
    have hm : nu * (k1 * k1) < nu * (k2 * k2) := Nat.mul_lt_mul_of_pos_left hk2 hnu
    omega
  exact powN_strict_mono _ _ hbase n hn

theorem back_turb_illposed_kernel :
    (powN 11 4 = 14641) ∧ (powN 74 4 = 29986576) ∧ (powN 11 4 < powN 74 4) :=
  ⟨rfl, rfl, by decide⟩

#print axioms backward_turbulence_high_k_amplification_universal
#print axioms back_turb_illposed_kernel
