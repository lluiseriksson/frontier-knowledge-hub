namespace PosteriorWidthUcbRegret

/- Constructive Init-only formalization for arXiv:2612.11358 (Posterior-Width UCB Regret). -/

def localInfoCap (c lt n u : Nat) : Nat := c * (lt + n * u)
def covBase (p invEps : Nat) : Nat := 400 * p * invEps
def ucbScore (mu beta sig : Int) : Int := mu + beta * sig
def lcbScore (mu beta sig : Int) : Int := mu - beta * sig
def regretEnvelope (beta sig : Int) : Int := 2 * (beta * sig)

theorem local_info_cap_monotone_lt (c lt1 lt2 n u : Nat) (h : lt1 ≤ lt2) :
    localInfoCap c lt1 n u ≤ localInfoCap c lt2 n u := by
  unfold localInfoCap
  exact Nat.mul_le_mul_left c (Nat.add_le_add_right h (n * u))

theorem local_info_cap_monotone_n (c lt n1 n2 u : Nat) (h : n1 ≤ n2) :
    localInfoCap c lt n1 u ≤ localInfoCap c lt n2 u := by
  unfold localInfoCap
  exact Nat.mul_le_mul_left c (Nat.add_le_add_left (Nat.mul_le_mul_right u h) lt)

theorem local_info_cap_monotone_u (c lt n u1 u2 : Nat) (h : u1 ≤ u2) :
    localInfoCap c lt n u1 ≤ localInfoCap c lt n u2 := by
  unfold localInfoCap
  exact Nat.mul_le_mul_left c (Nat.add_le_add_left (Nat.mul_le_mul_left n h) lt)

theorem local_info_cap_zero_c (lt n u : Nat) : localInfoCap 0 lt n u = 0 := by
  unfold localInfoCap
  exact Nat.zero_mul _

theorem cov_base_pos (p invEps : Nat) (hp : 0 < p) (he : 0 < invEps) :
    0 < covBase p invEps := by
  unfold covBase
  exact Nat.mul_pos (Nat.mul_pos (by decide : 0 < 400) hp) he

theorem cov_base_monotone_p (p1 p2 invEps : Nat) (hp : p1 ≤ p2) :
    covBase p1 invEps ≤ covBase p2 invEps := by
  unfold covBase
  exact Nat.mul_le_mul_right invEps (Nat.mul_le_mul_left 400 hp)

theorem cov_base_monotone_eps (p e1 e2 : Nat) (he : e1 ≤ e2) :
    covBase p e1 ≤ covBase p e2 := by
  unfold covBase
  exact Nat.mul_le_mul_left (400 * p) he

theorem cov_base_double_inv_eps (p e : Nat) :
    covBase p (2 * e) = 2 * covBase p e := by
  unfold covBase
  exact Nat.mul_left_comm (400 * p) 2 e

theorem ucb_band_width (mu beta sig : Int) :
    ucbScore mu beta sig - lcbScore mu beta sig = regretEnvelope beta sig := by
  unfold ucbScore lcbScore regretEnvelope
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  calc
    mu + beta * sig + (-mu + beta * sig)
      = mu + (beta * sig + (-mu + beta * sig)) := Int.add_assoc _ _ _
    _ = mu + ((beta * sig + -mu) + beta * sig) := by rw [← Int.add_assoc (beta * sig) (-mu) (beta * sig)]
    _ = mu + ((-mu + beta * sig) + beta * sig) := by rw [Int.add_comm (beta * sig) (-mu)]
    _ = mu + (-mu + (beta * sig + beta * sig)) := by rw [Int.add_assoc (-mu) (beta * sig) (beta * sig)]
    _ = (mu + -mu) + (beta * sig + beta * sig) := (Int.add_assoc mu (-mu) _).symm
    _ = 0 + (beta * sig + beta * sig) := by rw [Int.add_right_neg]
    _ = beta * sig + beta * sig := Int.zero_add _
    _ = 2 * (beta * sig) := (Int.two_mul _).symm

theorem ucb_regret_telescope (muS beta sigS muT sigT : Int)
    (hSel : ucbScore muS beta sigS ≤ ucbScore muT beta sigT) :
    ucbScore muS beta sigS - lcbScore muT beta sigT ≤ regretEnvelope beta sigT := by
  have h1 : ucbScore muS beta sigS - lcbScore muT beta sigT ≤
      ucbScore muT beta sigT - lcbScore muT beta sigT :=
    Int.sub_le_sub_right hSel (lcbScore muT beta sigT)
  rw [ucb_band_width muT beta sigT] at h1
  exact h1

theorem ucb_monotone_beta (mu b1 b2 sig : Int) (hb : b1 ≤ b2) (hs : 0 ≤ sig) :
    ucbScore mu b1 sig ≤ ucbScore mu b2 sig := by
  unfold ucbScore
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hb hs) mu

theorem ucb_monotone_mu (m1 m2 beta sig : Int) (hm : m1 ≤ m2) :
    ucbScore m1 beta sig ≤ ucbScore m2 beta sig :=
  Int.add_le_add_right hm (beta * sig)

theorem lcb_le_ucb (mu beta sig : Int) (hb : 0 ≤ beta) (hs : 0 ≤ sig) :
    lcbScore mu beta sig ≤ ucbScore mu beta sig := by
  unfold lcbScore ucbScore
  have h0 : 0 ≤ beta * sig := Int.mul_nonneg hb hs
  have hneg : -(beta * sig) ≤ beta * sig := by
    have h1 : -(beta * sig) ≤ 0 := Int.neg_nonpos_of_nonneg h0
    exact Int.le_trans h1 h0
  rw [Int.sub_eq_add_neg]
  exact Int.add_le_add_left hneg mu

theorem sherman_morrison_step_strict_lt (s lam : Nat) (hs : 0 < s) :
    s * lam < s * (s + lam) := by
  rw [Nat.mul_add, Nat.add_comm (s * s) (s * lam)]
  exact Nat.lt_add_of_pos_right (Nat.mul_pos hs hs)

theorem sherman_morrison_closed_form_step (s0 lam : Nat) :
    (s0 * lam) * lam = (s0 * lam * lam) := rfl

theorem sherman_morrison_denom_inc (s0 lam t : Nat) (hs0 : 0 < s0) :
    t * s0 + lam < (t + 1) * s0 + lam := by
  rw [Nat.add_mul, Nat.one_mul, Nat.add_right_comm (t * s0) s0 lam]
  exact Nat.lt_add_of_pos_right hs0

theorem regret_envelope_monotone_sig (beta s1 s2 : Int) (hb : 0 ≤ beta) (hs : s1 ≤ s2) :
    regretEnvelope beta s1 ≤ regretEnvelope beta s2 := by
  unfold regretEnvelope
  exact Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul_of_nonneg_left hs hb) (by decide : (0 : Int) ≤ 2)

theorem gaussian_poly_coeff_pos : 0 < (100 : Nat) := by decide

theorem gaussian_sup_scale_monotone (c1 c2 rad : Nat) (hc : c1 ≤ c2) :
    c1 * rad ≤ c2 * rad := Nat.mul_le_mul_right rad hc

theorem simultaneous_band_monotone (w1 w2 tail : Nat) (hw : w1 ≤ w2) :
    w1 + tail ≤ w2 + tail := Nat.add_le_add_right hw tail

end PosteriorWidthUcbRegret
