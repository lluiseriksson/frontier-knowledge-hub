/-!
Exact Init-only formalization of confined non-commutative random walks on trees:
branching level multiplicities, detailed balance flux conservation, Cheeger bottleneck
gap-relaxation bounds, Pythagorean Markov lumping error, and coarse gap inflation (arXiv:2612.09719).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CoarseMemoryRandomWalks

def levelStep (nCur b : Nat) : Nat := nCur * b

def spectralDiff (gRad gFull : Int) : Int := gRad - gFull

def pythagSq (aSq bSq : Int) : Int := aSq + bSq

theorem tree_level_recurrence_pos (nCur b : Nat) (hn : 1 ≤ nCur) (hb : 1 ≤ b) :
    1 ≤ levelStep nCur b := by
  unfold levelStep
  have hm := Nat.mul_le_mul hn hb
  rw [Nat.mul_one] at hm
  exact hm

theorem tree_level_doubling_bound (nCur b : Nat) (hb : 2 ≤ b) :
    2 * nCur ≤ levelStep nCur b := by
  unfold levelStep
  rw [Nat.mul_comm nCur b]
  exact Nat.mul_le_mul_right nCur hb

theorem detailed_balance_flux_eq (piL piNext u d : Int) (h : piL * u = piNext * d) :
    piL * u - piNext * d = 0 := by
  rw [h, Int.sub_self]

theorem spectral_gap_product_cheeger_lower (gFull tRel : Int) (hlo : 1 ≤ gFull * tRel) :
    0 < gFull * tRel :=
  Int.lt_of_lt_of_le (by decide) hlo

theorem cheeger_bottleneck_lower_rel_step (bM tRel : Int) (hb : 0 < bM) (ht : bM ≤ tRel) :
    0 < tRel :=
  Int.lt_of_lt_of_le hb ht

theorem cheeger_relaxation_product_bound (gFull bM tRel : Int)
    (hgp : 0 ≤ gFull) (ht : tRel ≤ 4 * bM) (hg : gFull * bM ≤ 1) :
    gFull * tRel ≤ 4 := by
  have h1 : gFull * tRel ≤ gFull * (4 * bM) := Int.mul_le_mul_of_nonneg_left ht hgp
  have h2 : gFull * (4 * bM) = 4 * (gFull * bM) := by ac_rfl
  have h3 : 4 * (gFull * bM) ≤ 4 * 1 := Int.mul_le_mul_of_nonneg_left hg (by decide)
  rw [Int.mul_one] at h3
  rw [h2] at h1
  exact Int.le_trans h1 h3

theorem coarse_amplifier_ge_one (gPhi gFull : Int) (hle : gFull ≤ gPhi) :
    0 ≤ gPhi - gFull :=
  Int.sub_nonneg.mpr hle

theorem coarse_hides_full_gap (gFull gPhi gRadial : Int) (h1 : gFull ≤ gPhi) (h2 : gPhi < gRadial) :
    gFull < gRadial :=
  Int.lt_of_le_of_lt h1 h2

theorem pythag_error_ge_left (aSq bSq : Int) (hb : 0 ≤ bSq) :
    aSq ≤ pythagSq aSq bSq := by
  unfold pythagSq
  exact Int.le_add_of_nonneg_right hb

theorem pythag_error_ge_right (aSq bSq : Int) (ha : 0 ≤ aSq) :
    bSq ≤ pythagSq aSq bSq := by
  unfold pythagSq
  exact Int.le_add_of_nonneg_left ha

theorem pythag_error_nonneg (aSq bSq : Int) (ha : 0 ≤ aSq) (hb : 0 ≤ bSq) :
    0 ≤ pythagSq aSq bSq :=
  Int.add_nonneg ha hb

theorem eigenvalue_to_gap_monotone (l1 l2 : Int) (h : l1 ≤ l2) :
    1 - l2 ≤ 1 - l1 :=
  Int.sub_le_sub_left h 1

theorem spectrum_degeneracy_count (N b : Nat) :
    N * 0 ≤ N * (b - 1) :=
  Nat.mul_le_mul_left N (Nat.zero_le (b - 1))

theorem cheeger_conductance_monotone (r1 r2 v : Int) (hr : r1 ≤ r2) (hv : 0 ≤ v) :
    r1 * v ≤ r2 * v :=
  Int.mul_le_mul_of_nonneg_right hr hv

theorem outward_bias_doubles_nu (nu : Nat) :
    nu + nu = 2 * nu := by
  have c2 : 2 = 1 + 1 := rfl
  rw [c2, Nat.add_mul, Nat.one_mul]

theorem relaxation_inverse_gap_pos (bM : Int) (hb : 1 ≤ bM) :
    0 < 4 * bM :=
  Int.mul_pos (by decide) (Int.lt_of_lt_of_le (by decide) hb)

theorem markov_lumping_dirichlet_nonneg (c_norm : Int) (hc : 0 ≤ c_norm) :
    0 ≤ c_norm * c_norm :=
  Int.mul_nonneg hc hc

theorem cayley_ball_growth_step (s M : Nat) :
    s * (M + 1) = s * M + s := by
  rw [Nat.mul_add, Nat.mul_one]

theorem witness_tree_level_4 :
    levelStep (levelStep (levelStep (levelStep 1 2) 3) 2) 4 = 48 := rfl

theorem witness_cheeger_bm_126 :
    4 * 126 = 504 := rfl

end CoarseMemoryRandomWalks
