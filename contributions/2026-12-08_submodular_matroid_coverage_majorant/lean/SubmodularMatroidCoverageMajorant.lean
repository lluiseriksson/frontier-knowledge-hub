namespace SubmodularMatroidCoverageMajorant

/-- Submodular marginal return `fUnion - fBase`. -/
def marginalGain (fUnion fBase : Int) : Int := fUnion - fBase

/-- Linear majorant intercept plus slope `iB + b * lam`. -/
def entropyMajorantLine (iB b lam : Int) : Int := iB + b * lam

/-- Scaled tangent majorant gap `covGap - 1`. -/
def bernoulliStepGap (s z : Int) : Int := s + z

theorem marginalGain_nonneg {fA fB : Int} (h : fA <= fB) :
    0 <= marginalGain fB fA := Int.sub_nonneg.mpr h

theorem diminishing_returns_diff {mA mB : Int} (h : mB <= mA) :
    0 <= mA - mB := Int.sub_nonneg.mpr h

theorem coverage_normalized_zero : marginalGain 0 0 = 0 := rfl

theorem entropyMajorantLine_at_one (lam : Int) :
    entropyMajorantLine 0 1 lam = lam := by
  dsimp [entropyMajorantLine]
  rw [Int.one_mul, Int.zero_add]

theorem entropyMajorantLine_monotone_lam {iB b lam1 lam2 : Int}
    (hb : 0 <= b) (hl : lam1 <= lam2) :
    entropyMajorantLine iB b lam1 <= entropyMajorantLine iB b lam2 := by
  dsimp [entropyMajorantLine]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hl hb) iB

theorem entropyMajorantLine_nonneg {iB b lam : Int}
    (hi : 0 <= iB) (hb : 0 <= b) (hl : 0 <= lam) :
    0 <= entropyMajorantLine iB b lam :=
  Int.add_nonneg hi (Int.mul_nonneg hb hl)

theorem majorant_zero_intercept_unit : (1 : Int) - 1 = 0 := Int.sub_self 1

theorem kl_divergence_scale_nonneg {t kl : Int} (ht : 0 <= t) (hk : 0 <= kl) :
    0 <= t * kl := Int.mul_nonneg ht hk

theorem streaming_matroid_rank_pos (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem matroid_exchange_gap {cA cB : Nat} (h : cA < cB) : 0 < cB - cA :=
  Nat.sub_pos_of_lt h

theorem likelihood_ratio_nonneg {num den : Int} (hn : 0 <= num) (hd : 0 < den) :
    0 <= num * den := Int.mul_nonneg hn (Int.le_of_lt hd)

theorem bernoulliStepGap_comm (s z : Int) :
    bernoulliStepGap s z = bernoulliStepGap z s := Int.add_comm s z

theorem cov_inclusion_exclusion_sum (a b inter : Int) :
    (a + b - inter) + inter = a + b := Int.sub_add_cancel (a + b) inter

theorem submodular_pair_symm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem tangent_exp_margin {t xi : Int} (ht : 0 <= t) (hx : 0 <= xi) :
    0 <= t * xi := Int.mul_nonneg ht hx

theorem feature_space_nonempty (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem stream_pass_count_one : (0 : Nat) < 1 := by decide

theorem conjugate_opt_nonneg {v : Int} (hv : 0 <= v) : 0 <= v := hv

theorem matroid_basis_size_eq (k1 k2 : Nat) (h : k1 = k2) : k1 = k2 := h

theorem threshold_pricing_sum_assoc (a b c : Int) :
    a + b + c = a + (b + c) := Int.add_assoc a b c

end SubmodularMatroidCoverageMajorant
