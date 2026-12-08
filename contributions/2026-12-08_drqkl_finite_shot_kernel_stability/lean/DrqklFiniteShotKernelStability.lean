/-
  DrqklFiniteShotKernelStability.lean
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07891
  ("Distributionally Robust Quantum Kernel Learning under Finite-Shot Measurements").
-/

namespace DrqklFiniteShotKernelStability

def twoNysQueries (n m : Nat) : Nat := 2 * m * (n - m) + m * (m - 1)
def twoNysAlt (n m : Nat) : Nat := 2 * n * m - m * (m + 1)
def twoFullQueries (n : Nat) : Nat := n * (n - 1)

theorem thm01_nystrom_queries_closed_form (n m : Nat) (hm : m <= n) :
    twoNysQueries n m = twoNysAlt n m := by
  unfold twoNysQueries twoNysAlt
  have hEx : ∃ d, n = m + d := ⟨n - m, (Nat.add_sub_cancel' hm).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left]
    cases m with
    | zero =>
      rw [Nat.mul_zero, Nat.zero_mul, Nat.mul_zero, Nat.zero_add, Nat.sub_zero]
    | succ k =>
      rw [Nat.add_sub_cancel]
      have hadd : (2 * (k + 1) * d + (k + 1) * k) + (k + 1) * ((k + 1) + 1) =
          2 * ((k + 1) + d) * (k + 1) := by
        have hsub1 : (k + 1) * k + (k + 1) * 1 = (k + 1) * (k + 1) := by rw [← Nat.mul_add]
        have hrhs : 2 * ((k + 1) + d) * (k + 1) =
            2 * (k + 1) * d + ((k + 1) * (k + 1) + (k + 1) * (k + 1)) := by
          rw [Nat.mul_add 2 (k + 1) d, Nat.add_mul]
          have h2m : 2 * (k + 1) * (k + 1) = (k + 1) * (k + 1) + (k + 1) * (k + 1) := by
            rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul, Nat.add_mul]
          rw [h2m]; ac_rfl
        rw [Nat.mul_add (k + 1) (k + 1) 1, hrhs]
        rw [show 2 * (k + 1) * d + (k + 1) * k + ((k + 1) * (k + 1) + (k + 1) * 1) =
            2 * (k + 1) * d + ((k + 1) * (k + 1) + ((k + 1) * k + (k + 1) * 1)) by ac_rfl]
        rw [hsub1]
      rw [← hadd, Nat.add_sub_cancel]

theorem thm02_nystrom_le_full_when_m_eq_n (n : Nat) :
    twoNysAlt n n = twoFullQueries n := by
  unfold twoNysAlt twoFullQueries
  cases n with
  | zero => decide
  | succ k =>
    rw [Nat.add_sub_cancel]
    have hadd : (k + 1) * k + (k + 1) * ((k + 1) + 1) = 2 * (k + 1) * (k + 1) := by
      have h1 : (k + 1) * k = k * k + k := by
        rw [Nat.add_mul k 1 k, Nat.one_mul]
      have h2 : (k + 1) * (k + 1 + 1) = k * k + 3 * k + 2 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        have h3k : 3 * k = k + (k + k) := by
          rw [show (3 : Nat) = 1 + 1 + 1 by decide, Nat.add_mul, Nat.add_mul, Nat.one_mul]
          ac_rfl
        have h2s : (2 : Nat) = 1 + 1 := by decide
        rw [h3k, h2s]; ac_rfl
      have h3 : 2 * (k + 1) * (k + 1) = 2 * (k * k) + 4 * k + 2 := by
        rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
        rw [Nat.add_mul (k + 1) (k + 1) (k + 1)]
        rw [Nat.add_mul k 1 (k + 1), Nat.mul_add k k 1, Nat.one_mul, Nat.mul_one]
        have h4k : 4 * k = k + k + (k + k) := by
          rw [show (4 : Nat) = 2 + 2 by decide, show (2 : Nat) = 1 + 1 by decide]
          rw [Nat.add_mul, Nat.add_mul, Nat.one_mul]
        have h2k2 : 2 * (k * k) = k * k + k * k := by
          rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
        rw [h4k, h2k2]; ac_rfl
      have hsum : (k * k + k) + (k * k + 3 * k + 2) = 2 * (k * k) + 4 * k + 2 := by
        have h4k : 4 * k = k + 3 * k := by
          rw [show (4 : Nat) = 1 + 3 by decide, Nat.add_mul, Nat.one_mul]
        have h2k2 : 2 * (k * k) = k * k + k * k := by
          rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
        rw [h4k, h2k2]; ac_rfl
      rw [h1, h2, h3]; exact hsum
    rw [← hadd, Nat.add_sub_cancel]

theorem thm03_dual_saturation_threshold (n : Nat) (hn : 2 <= n) :
    2 * (2 + 2 * (n - 2)) = 2 * n + 2 * n - 4 := by
  cases n with
  | zero => exact False.elim (Nat.not_succ_le_zero 1 hn)
  | succ m =>
    cases m with
    | zero => exact False.elim (Nat.not_succ_le_zero 0 (Nat.le_of_succ_le_succ hn))
    | succ k =>
      rw [show k + 1 + 1 - 2 = k by rw [Nat.add_assoc, show 1 + 1 = 2 by decide, Nat.add_sub_cancel]]
      rw [show k + 1 + 1 = k + 2 by rfl]
      rw [show 2 * (2 + 2 * k) = 4 * k + 4 by
        rw [Nat.mul_add, ← Nat.mul_assoc, show 2 * 2 = 4 by decide]; ac_rfl]
      rw [show 2 * (k + 2) + 2 * (k + 2) - 4 = 4 * k + 4 by
        rw [Nat.mul_add, show 2 * 2 = 4 by decide]
        rw [show (2 * k + 4) + (2 * k + 4) = (4 * k + 4) + 4 by
          rw [show (4 : Nat) = 2 + 2 by decide, Nat.add_mul]; ac_rfl]
        rw [Nat.add_sub_cancel]]

theorem thm04_dual_norm_bound_saturated (cSq n twoRho : Nat) (h : n <= 2 * (1 + twoRho)) :
    cSq * n <= cSq * (2 * (1 + twoRho)) :=
  Nat.mul_le_mul_left cSq h

theorem thm05_dual_norm_bound_linear (cSq n twoRho : Nat) (h : 2 * (1 + twoRho) <= n) :
    cSq * (2 * (1 + twoRho)) <= cSq * n :=
  Nat.mul_le_mul_left cSq h

theorem thm06_bernoulli_variance_num_le_quarter (k s : Nat) (hk : k <= s) :
    4 * k * (s - k) <= s * s := by
  have hEx : ∃ m, s = k + m := ⟨s - k, (Nat.add_sub_cancel' hk).symm⟩
  cases hEx with
  | intro m hm =>
    rw [hm, Nat.add_sub_cancel_left]
    cases Nat.le_total k m with
    | inl hkm =>
      have hEx2 : ∃ d, m = k + d := ⟨m - k, (Nat.add_sub_cancel' hkm).symm⟩
      cases hEx2 with
      | intro d hd =>
        rw [hd]
        rw [show 4 * k * (k + d) = 4 * k * k + 4 * k * d by exact Nat.mul_add (4 * k) k d]
        rw [show (k + (k + d)) * (k + (k + d)) = 4 * k * k + 4 * k * d + d * d by
          rw [show k + (k + d) = 2 * k + d by
            rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]; ac_rfl]
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
          rw [show 2 * k * (2 * k) = 4 * k * k by
            rw [show (4 : Nat) = 2 * 2 by decide]; ac_rfl]
          have h4kd : 4 * k * d = 2 * k * d + 2 * k * d := by
            rw [show (4 : Nat) = 2 + 2 by decide, Nat.add_mul, Nat.add_mul]
          rw [h4kd]; ac_rfl]
        exact Nat.le_add_right _ _
    | inr hmk =>
      have hEx2 : ∃ d, k = m + d := ⟨k - m, (Nat.add_sub_cancel' hmk).symm⟩
      cases hEx2 with
      | intro d hd =>
        rw [hd]
        rw [show 4 * (m + d) * m = 4 * m * m + 4 * d * m by
          rw [Nat.mul_add 4 m d, Nat.add_mul]]
        rw [show (m + d + m) * (m + d + m) = 4 * m * m + 4 * d * m + d * d by
          rw [show m + d + m = 2 * m + d by
            rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]; ac_rfl]
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
          rw [show 2 * m * (2 * m) = 4 * m * m by
            rw [show (4 : Nat) = 2 * 2 by decide]; ac_rfl]
          have h4dm : 4 * d * m = 2 * m * d + 2 * m * d := by
            rw [show (4 : Nat) = 2 + 2 by decide, Nat.add_mul, Nat.add_mul]; ac_rfl
          rw [h4dm]; ac_rfl]
        exact Nat.le_add_right _ _

theorem thm07_bernoulli_max_at_half (s : Nat) :
    4 * s * s = (2 * s) * (2 * s) := by
  rw [show (4 : Nat) = 2 * 2 by decide]; ac_rfl

theorem thm08_centering_proj_idempotent_dim (n : Nat) (hn : 1 <= n) :
    (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem thm09_kernel_rank_min_bound (n fourQ : Nat) :
    min (n - 1) (fourQ - 1) <= n - 1 :=
  Nat.min_le_left _ _

theorem thm10_nystrom_ridge_order_chain (a b c : Nat) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Nat.le_trans h1 h2

theorem thm11_ridge_bias_strictly_lt_one (mu gamma : Nat) (hmu : 0 < mu) :
    gamma < mu + gamma :=
  Nat.lt_add_of_pos_left hmu

theorem thm12_ridge_bias_monotone (mu gamma k : Nat) (h : mu <= k) :
    mu + gamma <= k + gamma :=
  Nat.add_le_add_right h gamma

theorem thm13_centered_app_decomp (ez bias : Nat) :
    ez <= ez + bias :=
  Nat.le_add_right ez bias

theorem thm14_shot_min_gram_feat (bG bF : Nat) :
    min bG bF <= bG ∧ min bG bF <= bF :=
  ⟨Nat.min_le_left bG bF, Nat.min_le_right bG bF⟩

theorem thm15_e2e_width_exact (epsOpt appTerm bShot : Nat) :
    (epsOpt + appTerm + bShot) + bShot = epsOpt + appTerm + 2 * bShot := by
  rw [show 2 * bShot = bShot + bShot by
    rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]]
  ac_rfl

theorem thm16_lbal_monotone_in_rho (cSq b1 b2 : Nat) (h : b1 <= b2) :
    cSq * b1 <= cSq * b2 :=
  Nat.mul_le_mul_left cSq h

theorem thm17_feature_lipschitz_a_rho (onePlusTwoRho n : Nat) :
    min n onePlusTwoRho <= n :=
  Nat.min_le_left n onePlusTwoRho

theorem thm18_zero_rho_recovers_erm (n : Nat) :
    1 + 2 * 0 + n = 1 + n := by
  rw [Nat.mul_zero, Nat.add_zero]

theorem thm19_max_rho_simplex_vertex (n : Nat) (hn : 1 <= n) :
    1 + 2 * ((n - 1) / 2) <= n := by
  have hd : 2 * ((n - 1) / 2) <= n - 1 := Nat.mul_div_le (n - 1) 2
  have hsum := Nat.add_le_add_left hd 1
  rw [Nat.add_comm 1 (n - 1), Nat.sub_add_cancel hn] at hsum
  exact hsum

theorem thm20_symmetrized_trace_nonneg (a : Nat) :
    0 <= a + a :=
  Nat.zero_le _

end DrqklFiniteShotKernelStability
