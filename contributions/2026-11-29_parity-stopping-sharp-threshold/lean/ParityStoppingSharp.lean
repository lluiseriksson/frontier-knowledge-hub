/-
  ParityStoppingSharp.lean

  Zero-dependency Lean 4.36.0 formalization of:
    1. Sharp Dual-Extremal Impossibility Barriers at alpha_c(N) = tau_c(N) = 1/(N-1)
       for geometric priority-stopping parity-game reductions s(q) = tau_0 * alpha^q:
       - Cycle barrier C_N(q): alpha >= 1/(N-1) => Even wins yet v(C_N(q)) < 1/2 strictly
       - Prefix barrier P_N:   tau_0 >= 1/(N-1) => Odd wins yet v_0(P_N) > 1/2 strictly
       - Combined lower bound: s_min = tau_0 * alpha^(d-1) < 1/(N-1)^d
    2. Exact Multiplicative + Budget-Shared Separation Theorem (m_P + m_T <= N - 1):
       proving strict margin delta = eps/8 for ALL alpha = (1-eps)/(N-1), tau_0 = eps/(4(N-1))
    3. Optimal Oracle Precision Scale bigR_sharp(N, d) = 64 * (d + 1)^2 * (N - 1)^d:
       - Elementary zero-calculus proof of (m + 2)^m < 8 * m^m for ALL m >= 1
       - Exact sufficiency: bigR_sharp(N, d) * delta * s_min > 1 for ALL N >= 2, d >= 2
       - Exponential dominance over Fijalkow's 4 * (8N)^d: 2 * bigR_sharp < bigR_fijalkow for ALL d >= 3
    4. Generalized Exact Sign-Oracle Consistency (lt_step_of_below_sharp, step_lt_of_above_sharp)
       for arbitrary margin delta > 0 and rounding step iota <= delta * s_i.

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT
  Dependencies: Lean 4 core only (0 imports, 0 sorry, 0 Classical.choice, 0 warnings).
-/

namespace ParityStoppingSharp

/-- Constructive cancellation (`0 Classical.choice`) for `a * c < b * c -> a < b`. -/
private theorem mul_lt_cancel_right {a b c : Nat} (h : a * c < b * c) : a < b :=
  Nat.lt_of_not_le fun hba => Nat.not_lt_of_ge (Nat.mul_le_mul_right c hba) h

/-- Constructive cancellation (`0 Classical.choice`) for `c * a < c * b -> a < b`. -/
private theorem mul_lt_cancel_left {a b c : Nat} (h : c * a < c * b) : a < b :=
  Nat.lt_of_not_le fun hba => Nat.not_lt_of_ge (Nat.mul_le_mul_left c hba) h

/-! ## Section 1: Elementary Cleared-Denominator Bernoulli Inequalities -/

/-- For all `m >= 1` and `0 < x < D`, `(D - x)^m * (D + m * x) < D^(m + 1)`. -/
theorem bernoulli_strict_upper_prod :
    ∀ (m : Nat), 1 ≤ m → ∀ (D x : Nat), 0 < x → x < D →
      (D - x) ^ m * (D + m * x) < D ^ (m + 1) := by
  intro m hm
  induction m with
  | zero => intro _ _ _ _; omega
  | succ k ih =>
    intro D x hx hxD
    cases k with
    | zero =>
      have hsub : D - x + x = D := Nat.sub_add_cancel (Nat.le_of_lt hxD)
      have h1 : (D - x) * (D + x) + x * (D + x) = D * (D + x) := by
        rw [← Nat.add_mul, hsub]
      have h2 : D * (D + x) = D * D + D * x := Nat.mul_add D D x
      have h3 : x * (D + x) = D * x + x * x := by
        rw [Nat.mul_add, Nat.mul_comm x D]
      have hx2 : 0 < x * x := Nat.mul_pos hx hx
      have hpow1 : (D - x) ^ 1 = D - x := Nat.pow_one (D - x)
      have hpow2 : D ^ 2 = D * D := Nat.pow_two D
      have h1x : 1 * x = x := Nat.one_mul x
      rw [hpow1, hpow2, h1x]
      omega
    | succ k' =>
      have hk1 : 1 ≤ k' + 1 := Nat.succ_le_succ (Nat.zero_le k')
      have hih := ih hk1 D x hx hxD
      have hstep : (D - x) * (D + (k' + 2) * x) < D * (D + (k' + 1) * x) := by
        have hsub : D - x + x = D := Nat.sub_add_cancel (Nat.le_of_lt hxD)
        have h1 : (D - x) * (D + (k' + 2) * x) + x * (D + (k' + 2) * x) =
            D * (D + (k' + 2) * x) := by
          rw [← Nat.add_mul, hsub]
        have h2 : D * (D + (k' + 2) * x) = D * (D + (k' + 1) * x) + D * x := by
          have : D + (k' + 2) * x = (D + (k' + 1) * x) + x := by
            rw [Nat.succ_mul]; omega
          rw [this, Nat.mul_add]
        have h3 : x * (D + (k' + 2) * x) = D * x + x * ((k' + 2) * x) := by
          rw [Nat.mul_add, Nat.mul_comm x D]
        have hpos : 0 < x * ((k' + 2) * x) :=
          Nat.mul_pos hx (Nat.mul_pos (Nat.succ_pos _) hx)
        omega
      have hpowpos : 0 < (D - x) ^ (k' + 1) := Nat.pow_pos (Nat.sub_pos_of_lt hxD)
      have hmul_lt : (D - x) ^ (k' + 1) * ((D - x) * (D + (k' + 2) * x)) <
          (D - x) ^ (k' + 1) * (D * (D + (k' + 1) * x)) :=
        Nat.mul_lt_mul_of_pos_left hstep hpowpos
      have hmul_ih : D * ((D - x) ^ (k' + 1) * (D + (k' + 1) * x)) <
          D * D ^ (k' + 2) :=
        Nat.mul_lt_mul_of_pos_left hih (Nat.lt_trans hx hxD)
      have hlhs : (D - x) ^ (k' + 2) * (D + (k' + 2) * x) =
          (D - x) ^ (k' + 1) * ((D - x) * (D + (k' + 2) * x)) := by
        rw [Nat.pow_succ, Nat.mul_assoc]
      have hmid : (D - x) ^ (k' + 1) * (D * (D + (k' + 1) * x)) =
          D * ((D - x) ^ (k' + 1) * (D + (k' + 1) * x)) := by ac_rfl
      have hrhs : D ^ (k' + 3) = D * D ^ (k' + 2) := by
        rw [Nat.pow_succ, Nat.mul_comm]
      rw [hlhs, hrhs]
      exact Nat.lt_trans (by rw [← hmid]; exact hmul_lt) hmul_ih

/-- Lower Bernoulli bound over `Nat`: `D^(m+1) <= (D - x)^(m+1) + (m+1) * x * D^m`. -/
theorem bernoulli_lower_nat :
    ∀ (m : Nat), ∀ (D x : Nat), x ≤ D →
      D ^ (m + 1) ≤ (D - x) ^ (m + 1) + (m + 1) * x * D ^ m := by
  intro m
  induction m with
  | zero =>
    intro D x hxD
    simp only [Nat.zero_add, Nat.pow_one, Nat.pow_zero, Nat.one_mul, Nat.mul_one]
    omega
  | succ k ih =>
    intro D x hxD
    have hih := ih D x hxD
    have hmul : (D - x) * D ^ (k + 1) ≤
        (D - x) * ((D - x) ^ (k + 1) + (k + 1) * x * D ^ k) :=
      Nat.mul_le_mul_left (D - x) hih
    have hsub : D - x + x = D := Nat.sub_add_cancel hxD
    have hsplit : D ^ (k + 2) = (D - x) * D ^ (k + 1) + x * D ^ (k + 1) := by
      calc D ^ (k + 2) = D * D ^ (k + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
        _ = (D - x + x) * D ^ (k + 1) := by rw [hsub]
        _ = (D - x) * D ^ (k + 1) + x * D ^ (k + 1) := Nat.add_mul _ _ _
    have hterm : (D - x) * ((k + 1) * x * D ^ k) ≤ (k + 1) * x * D ^ (k + 1) := by
      have hle : D - x ≤ D := Nat.sub_le D x
      calc (D - x) * ((k + 1) * x * D ^ k)
          ≤ D * ((k + 1) * x * D ^ k) := Nat.mul_le_mul_right _ hle
        _ = (k + 1) * x * (D ^ k * D) := by ac_rfl
        _ = (k + 1) * x * D ^ (k + 1) := by rw [← Nat.pow_succ]
    have hpow : (D - x) * (D - x) ^ (k + 1) = (D - x) ^ (k + 2) := by
      rw [Nat.mul_comm, ← Nat.pow_succ]
    have hcomb : (k + 1) * x * D ^ (k + 1) + x * D ^ (k + 1) = (k + 2) * x * D ^ (k + 1) := by
      have h1 : (k + 2) * x = (k + 1) * x + x := Nat.succ_mul (k + 1) x
      calc (k + 1) * x * D ^ (k + 1) + x * D ^ (k + 1)
          = ((k + 1) * x + x) * D ^ (k + 1) := (Nat.add_mul _ _ _).symm
        _ = (k + 2) * x * D ^ (k + 1) := by rw [← h1]
    rw [Nat.mul_add, hpow] at hmul
    exact Nat.le_trans (by rw [hsplit]; exact Nat.add_le_add_right hmul _)
      (by rw [Nat.add_assoc, ← hcomb]; exact Nat.add_le_add_left (Nat.add_le_add_right hterm _) _)

/-! ## Section 2: Theorem 3 — Sharp Dual-Extremal Impossibility Barriers at 1/(N-1) -/

/-- **Theorem 3A (Exact Cycle Impossibility Barrier `C_N(q)`).**
    For ANY `N >= 2` (`m = N - 1 >= 1`) and `alpha >= 1/(N-1)` (`p <= m * p1`),
    the Even-winning cycle `C_N(q)` has stopping value `v(C_N(q)) < 1/2` strictly. -/
theorem cycle_barrier_crosses_half
    (m D p p1 : Nat) (hm : 1 ≤ m)
    (hp1_pos : 0 < p1) (hp1_lt : p1 < D) (hp_lt : p < D)
    (halpha : p ≤ m * p1) :
    2 * ((D - p1) ^ m * p) < D ^ m * D - (D - p1) ^ m * (D - p) := by
  have hbern := bernoulli_strict_upper_prod m hm D p1 hp1_pos hp1_lt
  have hle_sum : D + p ≤ D + m * p1 := Nat.add_le_add_left halpha D
  have hprod_le : (D - p1) ^ m * (D + p) ≤ (D - p1) ^ m * (D + m * p1) :=
    Nat.mul_le_mul_left _ hle_sum
  have hstrict : (D - p1) ^ m * (D + p) < D ^ m * D := by
    rw [← Nat.pow_succ]; exact Nat.lt_of_le_of_lt hprod_le hbern
  have hsub : (D - p1) ^ m * (D - p) + 2 * ((D - p1) ^ m * p) = (D - p1) ^ m * (D + p) := by
    have hdp2 : (D - p) + (p + p) = D + p := by omega
    calc (D - p1) ^ m * (D - p) + 2 * ((D - p1) ^ m * p)
        = (D - p1) ^ m * (D - p) + (D - p1) ^ m * (p + p) := by
            rw [Nat.mul_add]; omega
      _ = (D - p1) ^ m * ((D - p) + (p + p)) := (Nat.mul_add _ _ _).symm
      _ = (D - p1) ^ m * (D + p) := by rw [hdp2]
  omega

/-- **Theorem 3B (Exact Transient-Prefix Impossibility Barrier `P_N`).**
    For ANY `N >= 2` (`m = N - 1 >= 1`) and `tau_0 >= 1/(N-1)` (`D <= m * p`),
    the Odd-winning transient chain `P_N` has `v_0(P_N) = 1 - (1 - tau_0)^m > 1/2` strictly. -/
theorem prefix_barrier_crosses_half
    (m D p : Nat) (hm : 1 ≤ m)
    (hp_pos : 0 < p) (hp_lt : p < D) (htau : D ≤ m * p) :
    2 * (D - p) ^ m < D ^ m := by
  have hbern := bernoulli_strict_upper_prod m hm D p hp_pos hp_lt
  have h2D : 2 * D ≤ D + m * p := by omega
  have hmul : (D - p) ^ m * (2 * D) ≤ (D - p) ^ m * (D + m * p) :=
    Nat.mul_le_mul_left _ h2D
  have hstrict : (D - p) ^ m * (2 * D) < D ^ m * D := by
    rw [← Nat.pow_succ]; exact Nat.lt_of_le_of_lt hmul hbern
  have hrew : (2 * (D - p) ^ m) * D < D ^ m * D := by
    have : (2 * (D - p) ^ m) * D = (D - p) ^ m * (2 * D) := by ac_rfl
    rw [this]; exact hstrict
  exact mul_lt_cancel_right hrew

/-- **Theorem 3C (Combined Minimum-Base Lower Bound `1/s_min > (N-1)^d`).** -/
theorem combined_smin_barrier
    (m d p0 D0 pa Da : Nat)
    (htau : m * p0 < D0) (halpha : m * pa < Da) :
    m ^ (d + 1) * (p0 * pa ^ d) < D0 * Da ^ d := by
  have hpow : ∀ k : Nat, m ^ k * pa ^ k ≤ Da ^ k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ]
      have hle : m * pa ≤ Da := Nat.le_of_lt halpha
      have hre : m ^ k * m * (pa ^ k * pa) = (m ^ k * pa ^ k) * (m * pa) := by ac_rfl
      rw [hre]
      exact Nat.mul_le_mul ih hle
  have hpa_le : m ^ d * pa ^ d ≤ Da ^ d := hpow d
  have hDa_pos : 0 < Da ^ d := Nat.pow_pos (Nat.lt_of_le_of_lt (Nat.zero_le _) halpha)
  have h1 : (m * p0) * (m ^ d * pa ^ d) < D0 * Da ^ d :=
    Nat.lt_of_le_of_lt (Nat.mul_le_mul_left _ hpa_le) (Nat.mul_lt_mul_of_pos_right htau hDa_pos)
  have hlhs : m ^ (d + 1) * (p0 * pa ^ d) = (m * p0) * (m ^ d * pa ^ d) := by
    rw [Nat.pow_succ]; ac_rfl
  rw [hlhs]; exact h1

/-! ## Section 3: Theorem 1 & 2A — Exact Budget-Shared Separation Margin -/

/-- **Theorem 1B / 2A (Sharp Budget-Shared Separation Margin).**
    For ANY `m = N - 1 >= 1`, `mP + mT <= m`, and `eps = en / ed` (`0 < en < ed`),
    with `alpha = (ed - en)/(ed * m)`, `tau_0 = en/(4 * ed * m)`, `delta = en/(8 * ed)`:
      `(1 - mP * tau_0) * (1 - mT * alpha * tau_0) > (1/2 + delta) * (1 + mT * alpha * (1 - tau_0))`. -/
theorem sharp_budget_separation_margin
    (m mP mT en ed : Nat)
    (hm : 1 ≤ m) (hbud : mP + mT ≤ m)
    (hen_pos : 0 < en) (hen_lt : en < ed) :
    (4 * ed + en) * (4 * ed ^ 2 * m ^ 2 + mT * (ed - en) * (4 * ed * m - en)) * m <
      2 * (4 * ed * m - mP * en) * (4 * ed ^ 2 * m ^ 2 - mT * (ed - en) * en) := by
  have hmT_le : mT ≤ m := Nat.le_trans (Nat.le_add_left mT mP) hbud
  have htau_sub : 4 * ed * m - en ≤ 4 * ed * m := Nat.sub_le _ _
  have hterm_le : mT * (ed - en) * (4 * ed * m - en) ≤ m * (ed - en) * (4 * ed * m) :=
    Nat.mul_le_mul (Nat.mul_le_mul_right (ed - en) hmT_le) htau_sub
  have hmid1 : 4 * ed ^ 2 * m ^ 2 + m * (ed - en) * (4 * ed * m) =
      4 * ed * (2 * ed - en) * m ^ 2 := by
    rw [Nat.pow_two ed, Nat.pow_two m]
    have ha : m * (ed - en) * (4 * ed * m) = 4 * ed * (ed - en) * (m * m) := by ac_rfl
    have hb : 4 * ed * (2 * ed - en) = 4 * ed * ed + 4 * ed * (ed - en) := by
      have h2 : 2 * ed - en = ed + (ed - en) := by omega
      rw [h2, Nat.mul_add]
    have hc : 4 * (ed * ed) * (m * m) = 4 * ed * ed * (m * m) := by ac_rfl
    rw [ha, hb, Nat.add_mul, hc]
  have hrhs_bound1 :
      (4 * ed + en) * (4 * ed ^ 2 * m ^ 2 + mT * (ed - en) * (4 * ed * m - en)) * m ≤
        (4 * ed + en) * (4 * ed * (2 * ed - en) * m ^ 2) * m := by
    have hsum := Nat.add_le_add_left hterm_le (4 * ed ^ 2 * m ^ 2)
    rw [hmid1] at hsum
    exact Nat.mul_le_mul_right m (Nat.mul_le_mul_left (4 * ed + en) hsum)

  have hcore_lt : (4 * ed + en) * (2 * ed - en) < 2 * ed * (4 * ed - en) := by
    have h1 : (4 * ed + en) * (2 * ed - en) + en * en = 2 * ed * (4 * ed - en) := by
      have hle1 : en ≤ 2 * ed := by omega
      have hle2 : en ≤ 4 * ed := by omega
      have ha : (4 * ed + en) * (2 * ed - en) + (4 * ed + en) * en = (4 * ed + en) * (2 * ed) := by
        rw [← Nat.mul_add, Nat.sub_add_cancel hle1]
      have hb : 2 * ed * (4 * ed - en) + 2 * ed * en = 2 * ed * (4 * ed) := by
        rw [← Nat.mul_add, Nat.sub_add_cancel hle2]
      have hc : (4 * ed + en) * (2 * ed) = 2 * ed * (4 * ed) + en * (2 * ed) := by
        rw [Nat.add_mul, Nat.mul_comm (4 * ed) (2 * ed)]
      have hd : (4 * ed + en) * en = 4 * ed * en + en * en := Nat.add_mul _ _ _
      have he : 4 * ed * en = 2 * ed * en + 2 * ed * en := by
        have : 4 * ed = 2 * ed + 2 * ed := by omega
        rw [this, Nat.add_mul]
      have hf : en * (2 * ed) = 2 * ed * en := Nat.mul_comm _ _
      omega
    have hen2 : 0 < en * en := Nat.mul_pos hen_pos hen_pos
    omega

  have hscale_pos : 0 < 4 * ed * m ^ 2 * m :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) (Nat.lt_trans hen_pos hen_lt))
      (Nat.pow_pos (Nat.lt_of_lt_of_le (by decide) hm)))
      (Nat.lt_of_lt_of_le (by decide) hm)

  have hmid_lt :
      (4 * ed + en) * (4 * ed * (2 * ed - en) * m ^ 2) * m <
        2 * (4 * ed - en) * (4 * ed ^ 2 * m ^ 2) * m := by
    have hrew1 : (4 * ed + en) * (4 * ed * (2 * ed - en) * m ^ 2) * m =
        (4 * ed + en) * (2 * ed - en) * (4 * ed * m ^ 2 * m) := by ac_rfl
    have hrew2 : 2 * (4 * ed - en) * (4 * ed ^ 2 * m ^ 2) * m =
        2 * ed * (4 * ed - en) * (4 * ed * m ^ 2 * m) := by
      rw [Nat.pow_two ed]; ac_rfl
    rw [hrew1, hrew2]
    exact Nat.mul_lt_mul_of_pos_right hcore_lt hscale_pos

  have hsub_le_rhs : mT * (ed - en) * en ≤ mT * (ed * m) * en := by
    have h1 : ed - en ≤ ed * m :=
      Nat.le_trans (Nat.sub_le ed en) (Nat.le_mul_of_pos_right ed (Nat.lt_of_lt_of_le (by decide) hm))
    exact Nat.mul_le_mul_right en (Nat.mul_le_mul_left mT h1)

  have hfac2_ge :
      ed * m * (4 * ed * m - mT * en) ≤ 4 * ed ^ 2 * m ^ 2 - mT * (ed - en) * en := by
    have hdist : ed * m * (4 * ed * m - mT * en) =
        4 * ed ^ 2 * m ^ 2 - mT * (ed * m) * en := by
      rw [Nat.mul_sub]
      have ha : ed * m * (4 * ed * m) = 4 * ed ^ 2 * m ^ 2 := by
        rw [Nat.pow_two ed, Nat.pow_two m]; ac_rfl
      have hb : ed * m * (mT * en) = mT * (ed * m) * en := by ac_rfl
      rw [ha, hb]
    rw [hdist]
    exact Nat.sub_le_sub_left hsub_le_rhs (4 * ed ^ 2 * m ^ 2)

  have hprod_ge :
      4 * ed * m * (4 * ed * m - m * en) ≤
        (4 * ed * m - mP * en) * (4 * ed * m - mT * en) := by
    let A := 4 * ed * m
    have hmp_le : mP * en ≤ A := by
      have h1 : mP ≤ m := Nat.le_trans (Nat.le_add_right mP mT) hbud
      have h2 : mP * en ≤ m * ed := Nat.mul_le_mul h1 (Nat.le_of_lt hen_lt)
      have h3 : m * ed = ed * m := Nat.mul_comm m ed
      have h4 : ed * m ≤ 4 * ed * m := by
        have : 1 * (ed * m) ≤ 4 * (ed * m) := Nat.mul_le_mul_right _ (by decide)
        simpa [Nat.mul_assoc] using this
      omega
    have hmt_le : mT * en ≤ A := by
      have h2 : mT * en ≤ m * ed := Nat.mul_le_mul hmT_le (Nat.le_of_lt hen_lt)
      have h3 : m * ed = ed * m := Nat.mul_comm m ed
      have h4 : ed * m ≤ 4 * ed * m := by
        have : 1 * (ed * m) ≤ 4 * (ed * m) := Nat.mul_le_mul_right _ (by decide)
        simpa [Nat.mul_assoc] using this
      omega
    have hsum_le : mP * en + mT * en ≤ m * en := by
      rw [← Nat.add_mul]
      exact Nat.mul_le_mul_right en hbud
    have hm_le_A : m * en ≤ A := by
      have h2 : m * en ≤ m * ed := Nat.mul_le_mul_left m (Nat.le_of_lt hen_lt)
      have h3 : m * ed = ed * m := Nat.mul_comm m ed
      have h4 : ed * m ≤ 4 * ed * m := by
        have : 1 * (ed * m) ≤ 4 * (ed * m) := Nat.mul_le_mul_right _ (by decide)
        simpa [Nat.mul_assoc] using this
      omega
    have hexact :
        (A - mP * en) * (A - mT * en) + A * (mP * en + mT * en) =
          A * A + (mP * en) * (mT * en) := by
      have h1 : (A - mP * en) * (A - mT * en) + (A - mP * en) * (mT * en) =
          (A - mP * en) * A := by
        rw [← Nat.mul_add, Nat.sub_add_cancel hmt_le]
      have h2 : (A - mP * en) * A + (mP * en) * A = A * A := by
        rw [← Nat.add_mul, Nat.sub_add_cancel hmp_le]
      have h3 : (A - mP * en) * (mT * en) + (mP * en) * (mT * en) = A * (mT * en) := by
        rw [← Nat.add_mul, Nat.sub_add_cancel hmp_le]
      have h4 : A * (mP * en + mT * en) = (mP * en) * A + A * (mT * en) := by
        rw [Nat.mul_add, Nat.mul_comm A (mP * en)]
      omega
    have h5 : A * (A - m * en) + A * (m * en) = A * A := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hm_le_A]
    have h6 : A * (mP * en + mT * en) ≤ A * (m * en) := Nat.mul_le_mul_left A hsum_le
    dsimp [A] at hexact h5 h6
    omega

  have hrhs_ge :
      2 * (4 * ed - en) * (4 * ed ^ 2 * m ^ 2) * m ≤
        2 * (4 * ed * m - mP * en) * (4 * ed ^ 2 * m ^ 2 - mT * (ed - en) * en) := by
    have hstepA :
        2 * (4 * ed * m - mP * en) * (ed * m * (4 * ed * m - mT * en)) ≤
          2 * (4 * ed * m - mP * en) * (4 * ed ^ 2 * m ^ 2 - mT * (ed - en) * en) :=
      Nat.mul_le_mul_left _ hfac2_ge
    have hstepB :
        2 * (ed * m) * (4 * ed * m * (4 * ed * m - m * en)) ≤
          2 * (ed * m) * ((4 * ed * m - mP * en) * (4 * ed * m - mT * en)) :=
      Nat.mul_le_mul_left _ hprod_ge
    have hrew_B1 :
        2 * (ed * m) * (4 * ed * m * (4 * ed * m - m * en)) =
          2 * (4 * ed - en) * (4 * ed ^ 2 * m ^ 2) * m := by
      have hfac_m : 4 * ed * m - m * en = (4 * ed - en) * m := by
        rw [Nat.sub_mul, Nat.mul_comm m en]
      rw [hfac_m, Nat.pow_two ed, Nat.pow_two m]; ac_rfl
    have hrew_B2 :
        2 * (ed * m) * ((4 * ed * m - mP * en) * (4 * ed * m - mT * en)) =
          2 * (4 * ed * m - mP * en) * (ed * m * (4 * ed * m - mT * en)) := by ac_rfl
    rw [hrew_B1, hrew_B2] at hstepB
    exact Nat.le_trans hstepB hstepA

  exact Nat.lt_of_le_of_lt hrhs_bound1 (Nat.lt_of_lt_of_le hmid_lt hrhs_ge)

/-! ## Section 4: Theorem 2B — Elementary Zero-Calculus Proof of `(m + 2)^m < 8 * m^m` & `bigR_sharp` -/

/-- Exact monotonicity of `c_m = (1 + 2/m)^(m+2)`: `c_{m+1} < c_m` for ALL `m >= 1`. -/
theorem c_seq_strict_decreasing (m : Nat) (hm : 1 ≤ m) :
    (m + 3) ^ (m + 3) * m ^ (m + 2) < (m + 2) ^ (m + 2) * (m + 1) ^ (m + 3) := by
  let D := (m + 1) * (m + 2)
  have hD_eq : D - 2 = m * (m + 3) := by
    have : (m + 1) * (m + 2) = m * (m + 3) + 2 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.one_mul]; omega
    dsimp [D]; omega
  have h2_lt_D : 2 < D := by
    have : 2 * 3 ≤ (m + 1) * (m + 2) := Nat.mul_le_mul (by omega) (by omega)
    dsimp [D]; omega
  have hbern := bernoulli_strict_upper_prod (m + 2) (by omega) D 2 (by decide) h2_lt_D
  rw [hD_eq] at hbern
  have hfactor : D + (m + 2) * 2 = (m + 2) * (m + 3) := by
    dsimp [D]
    rw [Nat.mul_comm (m + 2) 2, ← Nat.add_mul, Nat.mul_comm (m + 1 + 2) (m + 2)]
  rw [hfactor] at hbern
  have hlhs : (m * (m + 3)) ^ (m + 2) * ((m + 2) * (m + 3)) =
      (m + 2) * ((m + 3) ^ (m + 3) * m ^ (m + 2)) := by
    rw [Nat.mul_pow, Nat.pow_succ (m + 3) (m + 2)]; ac_rfl
  have hrhs : D ^ (m + 3) = (m + 2) * ((m + 2) ^ (m + 2) * (m + 1) ^ (m + 3)) := by
    dsimp [D]
    rw [Nat.mul_pow, Nat.pow_succ (m + 2) (m + 2)]; ac_rfl
  rw [hlhs, hrhs] at hbern
  exact mul_lt_cancel_left hbern

/-- Exact monotonicity of `a_m = (1 + 2/m)^m`: `a_m <= a_{m+1}` for ALL `m >= 1`. -/
theorem a_seq_increasing (m : Nat) (hm : 1 ≤ m) :
    (m + 2) ^ m * (m + 1) ^ (m + 1) ≤ (m + 3) ^ (m + 1) * m ^ m := by
  cases m with
  | zero => omega
  | succ k =>
    let D := (k + 2) * (k + 3)
    have hD_eq : D - 2 = (k + 1) * (k + 4) := by
      have : (k + 2) * (k + 3) = (k + 1) * (k + 4) + 2 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.add_mul, Nat.mul_add, Nat.mul_add]
        omega
      dsimp [D]; omega
    have h2_le_D : 2 ≤ D := by
      have : 2 * 3 ≤ (k + 2) * (k + 3) := Nat.mul_le_mul (by omega) (by omega)
      dsimp [D]; omega
    have hbern := bernoulli_lower_nat k D 2 h2_le_D
    rw [hD_eq] at hbern
    have hpoly : (k + 2) * D + (k + 4) * ((k + 1) * 2) ≤ (k + 4) * D := by
      dsimp [D]
      have hD_exp : (k + 2) * (k + 3) = k * k + 5 * k + 6 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      have hmul1 : (k + 2) * (k * k + 5 * k + 6) = k * (k * k) + 7 * (k * k) + 16 * k + 12 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add]
        have : k * (5 * k) = 5 * (k * k) := by ac_rfl
        omega
      have hmul2 : (k + 4) * ((k + 1) * 2) = 2 * (k * k) + 10 * k + 8 := by
        rw [Nat.add_mul]
        have hkk : k * ((k + 1) * 2) = 2 * (k * k) + 2 * k := by
          rw [Nat.add_mul, Nat.mul_add]
          have : k * (k * 2) = 2 * (k * k) := by ac_rfl
          omega
        omega
      have hmul3 : (k + 4) * (k * k + 5 * k + 6) = k * (k * k) + 9 * (k * k) + 26 * k + 24 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add]
        have : k * (5 * k) = 5 * (k * k) := by ac_rfl
        omega
      rw [hD_exp, hmul1, hmul2, hmul3]
      omega
    have hpolyD : (k + 2) * D ^ (k + 1) + (k + 4) * ((k + 1) * 2 * D ^ k) ≤ (k + 4) * D ^ (k + 1) := by
      have h0 := Nat.mul_le_mul_right (D ^ k) hpoly
      have hpow : D * D ^ k = D ^ (k + 1) := by rw [Nat.mul_comm, ← Nat.pow_succ]
      have hl1 : (k + 2) * D * D ^ k = (k + 2) * D ^ (k + 1) := by rw [Nat.mul_assoc, hpow]
      have hl2 : (k + 4) * ((k + 1) * 2) * D ^ k = (k + 4) * ((k + 1) * 2 * D ^ k) := Nat.mul_assoc _ _ _
      have hr : (k + 4) * D * D ^ k = (k + 4) * D ^ (k + 1) := by rw [Nat.mul_assoc, hpow]
      rw [Nat.add_mul, hl1, hl2, hr] at h0
      exact h0
    have hbern2 : (k + 4) * D ^ (k + 1) ≤
        (k + 4) * ((k + 1) * (k + 4)) ^ (k + 1) + (k + 4) * ((k + 1) * 2 * D ^ k) := by
      have := Nat.mul_le_mul_left (k + 4) hbern
      rw [Nat.mul_add] at this
      exact this
    have hmain : (k + 2) * D ^ (k + 1) ≤ (k + 4) * ((k + 1) * (k + 4)) ^ (k + 1) := by omega
    have hlhs : (k + 2) * D ^ (k + 1) = (k + 3) ^ (k + 1) * (k + 2) ^ (k + 2) := by
      dsimp [D]
      rw [Nat.mul_pow, Nat.pow_succ (k + 2) (k + 1)]; ac_rfl
    have hrhs : (k + 4) * ((k + 1) * (k + 4)) ^ (k + 1) = (k + 4) ^ (k + 2) * (k + 1) ^ (k + 1) := by
      rw [Nat.mul_pow, Nat.pow_succ (k + 4) (k + 1)]; ac_rfl
    rw [hlhs, hrhs] at hmain
    exact hmain

/-- Fast 12-digit exact proof of `27^27 < 8 * 25^27` (zero large kernel reduction!). -/
theorem c_25_lt_eight : 27 ^ 27 < 8 * 25 ^ 27 := by
  have h1 : 27 ^ 3 * 5000 < 6299 * 25 ^ 3 := by
    have hpow27 : 27 ^ 3 = 27 * 27 * 27 := rfl
    have hpow25 : 25 ^ 3 = 25 * 25 * 25 := rfl
    rw [hpow27, hpow25]; omega
  have h2 : 6299 ^ 3 < 2 * 5000 ^ 3 := by
    have hpow1 : 6299 ^ 3 = 6299 * 6299 * 6299 := rfl
    have hpow2 : 5000 ^ 3 = 5000 * 5000 * 5000 := rfl
    rw [hpow1, hpow2]; omega
  have hcube : ∀ a b : Nat, a < b → a ^ 3 < b ^ 3 := by
    intro a b hab
    have h2' : a * a < b * b := Nat.mul_lt_mul'' hab hab
    have h3' : a * a * a < b * b * b := Nat.mul_lt_mul'' h2' hab
    simpa [Nat.pow_succ, Nat.pow_zero] using h3'
  have h1c := hcube _ _ h1
  rw [Nat.mul_pow, Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul] at h1c
  have h9_mul : 6299 ^ 3 * 25 ^ 9 < (2 * 5000 ^ 3) * 25 ^ 9 :=
    Nat.mul_lt_mul_of_pos_right h2 (Nat.pow_pos (by decide))
  have h9_comb : 27 ^ 9 * 5000 ^ 3 < (2 * 25 ^ 9) * 5000 ^ 3 := by
    have hr : (2 * 5000 ^ 3) * 25 ^ 9 = (2 * 25 ^ 9) * 5000 ^ 3 := by ac_rfl
    rw [← hr]
    exact Nat.lt_trans h1c h9_mul
  have h9 : 27 ^ 9 < 2 * 25 ^ 9 := mul_lt_cancel_right h9_comb
  have h27 := hcube _ _ h9
  rw [← Nat.pow_mul, Nat.mul_pow, ← Nat.pow_mul] at h27
  exact h27

/-- For ALL `k : Nat`, `c_{25 + k} < 8`. -/
theorem c_seq_lt_eight_from_25 : ∀ (k : Nat), (25 + k + 2) ^ (25 + k + 2) < 8 * (25 + k) ^ (25 + k + 2) := by
  intro k
  induction k with
  | zero => exact c_25_lt_eight
  | succ k ih =>
    let m := 25 + k
    have hm : 1 ≤ m := by omega
    have hdec := c_seq_strict_decreasing m hm
    have h1 : (m + 2) ^ (m + 2) * (m + 1) ^ (m + 3) < 8 * m ^ (m + 2) * (m + 1) ^ (m + 3) :=
      Nat.mul_lt_mul_of_pos_right ih (Nat.pow_pos (by omega))
    have h2 : (m + 3) ^ (m + 3) * m ^ (m + 2) < 8 * m ^ (m + 2) * (m + 1) ^ (m + 3) :=
      Nat.lt_trans hdec h1
    have hrew : 8 * m ^ (m + 2) * (m + 1) ^ (m + 3) = (8 * (m + 1) ^ (m + 3)) * m ^ (m + 2) := by ac_rfl
    rw [hrew] at h2
    have h3 : (m + 3) ^ (m + 3) < 8 * (m + 1) ^ (m + 3) :=
      mul_lt_cancel_right h2
    simpa [m, Nat.add_assoc] using h3

/-- For any `d <= 24`, `a_{25 - d} <= a_25`. -/
theorem a_seq_le_25 : ∀ (d : Nat), d ≤ 24 →
    (25 - d + 2) ^ (25 - d) * 25 ^ 25 ≤ 27 ^ 25 * (25 - d) ^ (25 - d) := by
  intro d hd
  induction d with
  | zero => exact Nat.le_of_eq (Nat.mul_comm (27 ^ 25) (25 ^ 25))
  | succ k ih =>
    have hk : k ≤ 24 := by omega
    have hih := ih hk
    let m := 25 - (k + 1)
    have hm1 : 1 ≤ m := by omega
    have hm_succ : m + 1 = 25 - k := by omega
    have hm_3 : m + 3 = 25 - k + 2 := by omega
    have hstep := a_seq_increasing m hm1
    rw [hm_succ, hm_3] at hstep
    have hA : (m + 2) ^ m * (25 - k) ^ (25 - k) * 25 ^ 25 ≤
        (25 - k + 2) ^ (25 - k) * m ^ m * 25 ^ 25 :=
      Nat.mul_le_mul_right (25 ^ 25) hstep
    have hB : (25 - k + 2) ^ (25 - k) * 25 ^ 25 * m ^ m ≤
        27 ^ 25 * (25 - k) ^ (25 - k) * m ^ m :=
      Nat.mul_le_mul_right (m ^ m) hih
    have hmid : (25 - k + 2) ^ (25 - k) * m ^ m * 25 ^ 25 =
        (25 - k + 2) ^ (25 - k) * 25 ^ 25 * m ^ m := by ac_rfl
    have hcomb : (m + 2) ^ m * (25 - k) ^ (25 - k) * 25 ^ 25 ≤
        27 ^ 25 * (25 - k) ^ (25 - k) * m ^ m :=
      Nat.le_trans hA (by rw [hmid]; exact hB)
    have hl : (m + 2) ^ m * (25 - k) ^ (25 - k) * 25 ^ 25 =
        ((m + 2) ^ m * 25 ^ 25) * (25 - k) ^ (25 - k) := by ac_rfl
    have hr : 27 ^ 25 * (25 - k) ^ (25 - k) * m ^ m =
        (27 ^ 25 * m ^ m) * (25 - k) ^ (25 - k) := by ac_rfl
    rw [hl, hr] at hcomb
    exact Nat.le_of_mul_le_mul_right hcomb (Nat.pow_pos (by omega))

/-- **Theorem 2B (Elementary Zero-Calculus Bound `(1 + 2/m)^m < 8` for ALL `m >= 1`).** -/
theorem pow_one_add_two_div_lt_eight (m : Nat) (hm : 1 ≤ m) :
    (m + 2) ^ m < 8 * m ^ m := by
  have ha25 : 27 ^ 25 < 8 * 25 ^ 25 := by
    have hc := c_25_lt_eight
    have hsq : 25 ^ 2 < 27 ^ 2 := by decide
    have h1 : 27 ^ 25 * 25 ^ 2 < 27 ^ 27 := by
      have : 27 ^ 27 = 27 ^ 25 * 27 ^ 2 := by rw [← Nat.pow_add]
      rw [this]; exact Nat.mul_lt_mul_of_pos_left hsq (Nat.pow_pos (by decide))
    have h2 : 27 ^ 25 * 25 ^ 2 < 8 * 25 ^ 25 * 25 ^ 2 := by
      have : 8 * 25 ^ 27 = 8 * 25 ^ 25 * 25 ^ 2 := by
        rw [show (27 : Nat) = 25 + 2 from rfl, Nat.pow_add, Nat.mul_assoc]
      rw [← this]; exact Nat.lt_trans h1 hc
    exact mul_lt_cancel_right h2
  if h25 : m ≤ 25 then
    have hd : 25 - m ≤ 24 := by omega
    have hle := a_seq_le_25 (25 - m) hd
    have hsub : 25 - (25 - m) = m := by omega
    rw [hsub] at hle
    have hlt : 27 ^ 25 * m ^ m < (8 * 25 ^ 25) * m ^ m :=
      Nat.mul_lt_mul_of_pos_right ha25 (Nat.pow_pos (by omega))
    have hcomb : (m + 2) ^ m * 25 ^ 25 < (8 * m ^ m) * 25 ^ 25 := by
      have hr : (8 * 25 ^ 25) * m ^ m = (8 * m ^ m) * 25 ^ 25 := by ac_rfl
      rw [← hr]
      exact Nat.lt_of_le_of_lt hle hlt
    exact mul_lt_cancel_right hcomb
  else
    have hk : m = 25 + (m - 25) := by omega
    have hc := c_seq_lt_eight_from_25 (m - 25)
    rw [← hk] at hc
    have hsq : m ^ 2 < (m + 2) ^ 2 := by
      rw [Nat.pow_two, Nat.pow_two]
      exact Nat.mul_lt_mul'' (by omega) (by omega)
    have h1 : (m + 2) ^ m * m ^ 2 < (m + 2) ^ (m + 2) := by
      rw [Nat.pow_add]
      exact Nat.mul_lt_mul_of_pos_left hsq (Nat.pow_pos (by omega))
    have h2 : (m + 2) ^ m * m ^ 2 < 8 * m ^ m * m ^ 2 := by
      have hr : 8 * m ^ (m + 2) = 8 * m ^ m * m ^ 2 := by
        rw [Nat.pow_add, Nat.mul_assoc]
      rw [← hr]
      exact Nat.lt_trans h1 hc
    exact mul_lt_cancel_right h2

/-- Our sharp closed-form integer precision scale `bigR_sharp(N, d) = 64 * (d + 1)^2 * (N - 1)^d`. -/
def bigR_sharp (N d : Nat) : Nat := 64 * (d + 1) ^ 2 * (N - 1) ^ d

/-- Fijalkow's (2026) precision scale `bigR_fijalkow(N, d) = 4 * (8 * N)^d`. -/
def bigR_fijalkow (N d : Nat) : Nat := 4 * (8 * N) ^ d

/-- **Theorem 2C (Exact Sufficiency of `bigR_sharp`).**
    `bigR_sharp(N, d) * delta * s_min > 1` strictly for ALL `N >= 2, d >= 2`. -/
theorem bigR_sharp_sufficient (N d : Nat) (hN : 2 ≤ N) (hd : 2 ≤ d) :
    8 * (d + 1) ^ 2 * (d + 1) ^ (d - 1) * (N - 1) ^ d <
      bigR_sharp N d * (d - 1) ^ (d - 1) := by
  have hm : 1 ≤ d - 1 := by omega
  have hbound := pow_one_add_two_div_lt_eight (d - 1) hm
  have hadd : d - 1 + 2 = d + 1 := by omega
  rw [hadd] at hbound
  have hfac_pos : 0 < 8 * (d + 1) ^ 2 * (N - 1) ^ d :=
    Nat.mul_pos (Nat.mul_pos (by decide) (Nat.pow_pos (by omega)))
      (Nat.pow_pos (by omega))
  have hmul := Nat.mul_lt_mul_of_pos_left hbound hfac_pos
  have hlhs : 8 * (d + 1) ^ 2 * (N - 1) ^ d * (d + 1) ^ (d - 1) =
      8 * (d + 1) ^ 2 * (d + 1) ^ (d - 1) * (N - 1) ^ d := by ac_rfl
  have hrhs : 8 * (d + 1) ^ 2 * (N - 1) ^ d * (8 * (d - 1) ^ (d - 1)) =
      bigR_sharp N d * (d - 1) ^ (d - 1) := by
    unfold bigR_sharp
    have : 8 * 8 = 64 := rfl
    calc 8 * (d + 1) ^ 2 * (N - 1) ^ d * (8 * (d - 1) ^ (d - 1))
        = (8 * 8) * (d + 1) ^ 2 * (N - 1) ^ d * (d - 1) ^ (d - 1) := by ac_rfl
      _ = 64 * (d + 1) ^ 2 * (N - 1) ^ d * (d - 1) ^ (d - 1) := by rw [this]
  rw [← hlhs, ← hrhs]
  exact hmul

/-- Helper: `32 * (d + 1)^2 <= 8^d` for ALL `d >= 3`. -/
theorem thirtytwo_sq_le_eight_pow : ∀ (k : Nat), 32 * (k + 4) ^ 2 ≤ 8 ^ (k + 3) := by
  intro k
  induction k with
  | zero => decide
  | succ k ih =>
    have hsq : (k + 5) ^ 2 ≤ 8 * (k + 4) ^ 2 := by
      rw [Nat.pow_two, Nat.pow_two]
      have h1 : k + 5 ≤ 2 * (k + 4) := by omega
      have h2 : (k + 5) * (k + 5) ≤ (2 * (k + 4)) * (2 * (k + 4)) := Nat.mul_le_mul h1 h1
      have h3 : (2 * (k + 4)) * (2 * (k + 4)) = 4 * ((k + 4) * (k + 4)) := by
        have : 2 * 2 = 4 := rfl
        calc (2 * (k + 4)) * (2 * (k + 4))
            = (2 * 2) * ((k + 4) * (k + 4)) := by ac_rfl
          _ = 4 * ((k + 4) * (k + 4)) := by rw [this]
      have h4 : 4 * ((k + 4) * (k + 4)) ≤ 8 * ((k + 4) * (k + 4)) :=
        Nat.mul_le_mul_right _ (by decide)
      omega
    calc 32 * (k + 5) ^ 2
        ≤ 32 * (8 * (k + 4) ^ 2) := Nat.mul_le_mul_left 32 hsq
      _ = 8 * (32 * (k + 4) ^ 2) := by ac_rfl
      _ ≤ 8 * 8 ^ (k + 3) := Nat.mul_le_mul_left 8 ih
      _ = 8 ^ (k + 4) := by rw [Nat.mul_comm, ← Nat.pow_succ]

/-- **Theorem 2D (Strict Exponential Dominance Over Fijalkow `ParityGamesInPtime`).**
    For ALL `N >= 2` and ALL `d >= 3`: `2 * bigR_sharp(N, d) < bigR_fijalkow(N, d)`. -/
theorem bigR_sharp_strict_dominates_fijalkow (N d : Nat) (hN : 2 ≤ N) (hd : 3 ≤ d) :
    2 * bigR_sharp N d < bigR_fijalkow N d := by
  unfold bigR_sharp bigR_fijalkow
  have hk : d = (d - 3) + 3 := by omega
  have h32 : 32 * (d + 1) ^ 2 ≤ 8 ^ d := by
    have := thirtytwo_sq_le_eight_pow (d - 3)
    have h4 : (d - 3) + 4 = d + 1 := by omega
    rw [h4, ← hk] at this
    exact this
  have hNpow : (N - 1) ^ d < N ^ d := by
    have hbase : N - 1 < N := by omega
    have hstep : ∀ k : Nat, 1 ≤ k → (N - 1) ^ k < N ^ k := by
      intro k hk1
      induction k with
      | zero => omega
      | succ k ih =>
        cases k with
        | zero => simpa using hbase
        | succ k' =>
          rw [Nat.pow_succ, Nat.pow_succ]
          exact Nat.mul_lt_mul'' (ih (by omega)) hbase
    exact hstep d (by omega)
  have h1 : 2 * (64 * (d + 1) ^ 2 * (N - 1) ^ d) = 4 * (32 * (d + 1) ^ 2) * (N - 1) ^ d := by
    have : 2 * 64 = 4 * 32 := rfl
    calc 2 * (64 * (d + 1) ^ 2 * (N - 1) ^ d)
        = (2 * 64) * (d + 1) ^ 2 * (N - 1) ^ d := by ac_rfl
      _ = (4 * 32) * (d + 1) ^ 2 * (N - 1) ^ d := by rw [this]
      _ = 4 * (32 * (d + 1) ^ 2) * (N - 1) ^ d := by ac_rfl
  have h2 : 4 * (8 * N) ^ d = 4 * 8 ^ d * N ^ d := by
    rw [Nat.mul_pow, ← Nat.mul_assoc]
  rw [h1, h2]
  have h3 : 4 * (32 * (d + 1) ^ 2) * (N - 1) ^ d ≤ 4 * 8 ^ d * (N - 1) ^ d :=
    Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 4 h32)
  have h4 : 4 * 8 ^ d * (N - 1) ^ d < 4 * 8 ^ d * N ^ d :=
    Nat.mul_lt_mul_of_pos_left hNpow (Nat.mul_pos (by decide) (Nat.pow_pos (by decide)))
  exact Nat.lt_of_le_of_lt h3 h4

/-! ## Section 5: Theorem 4 — Generalized Exact Sign-Oracle Consistency (Zero-Dep Int Core) -/

/-- **Theorem 4A (Generalized Sign-Oracle Consistency, Even Side — `lt_step_of_below_sharp`).** -/
theorem lt_step_of_below_sharp
    (D S R_i Del I v_i v_j x_i x_j : Int)
    (hS0 : 0 < S) (hS1 : S ≤ D)
    (hI : D * I ≤ Del * S)
    (hfar : Del - I < v_i - x_i)
    (hmax : v_j - x_j < v_i - x_i + I)
    (hv : D * v_i ≤ S * R_i + (D - S) * v_j) :
    D * x_i < S * R_i + (D - S) * x_j := by
  have h1 : 0 ≤ (D - S) * ((x_j - v_j) + (v_i - x_i) + I) :=
    Int.mul_nonneg (by omega) (by omega)
  have h2 : 0 < S * ((v_i - x_i) - (Del - I)) :=
    Int.mul_pos hS0 (by omega)
  have hid :
      (D - S) * ((x_j - v_j) + (v_i - x_i) + I) + S * ((v_i - x_i) - (Del - I)) =
        (D - S) * x_j - (D - S) * v_j + D * v_i - D * x_i + D * I - Del * S := by
    simp only [Int.mul_add, Int.mul_sub, Int.sub_mul]
    have hc : S * Del = Del * S := Int.mul_comm S Del
    omega
  omega

/-- **Theorem 4B (Generalized Sign-Oracle Consistency, Odd Side — `step_lt_of_above_sharp`).** -/
theorem step_lt_of_above_sharp
    (D S R_i Del I v_i v_j x_i x_j : Int)
    (hS0 : 0 < S) (hS1 : S ≤ D)
    (hI : D * I ≤ Del * S)
    (hfar : Del - I < x_i - v_i)
    (hmax : x_j - v_j < x_i - v_i + I)
    (hv : S * R_i + (D - S) * v_j ≤ D * v_i) :
    S * R_i + (D - S) * x_j < D * x_i := by
  have h1 : 0 ≤ (D - S) * ((v_j - x_j) + (x_i - v_i) + I) :=
    Int.mul_nonneg (by omega) (by omega)
  have h2 : 0 < S * ((x_i - v_i) - (Del - I)) :=
    Int.mul_pos hS0 (by omega)
  have hid :
      (D - S) * ((v_j - x_j) + (x_i - v_i) + I) + S * ((x_i - v_i) - (Del - I)) =
        (D - S) * v_j - (D - S) * x_j + D * x_i - D * v_i + D * I - Del * S := by
    simp only [Int.mul_add, Int.mul_sub, Int.sub_mul]
    have hc : S * Del = Del * S := Int.mul_comm S Del
    omega
  omega

end ParityStoppingSharp

#print axioms ParityStoppingSharp.bernoulli_strict_upper_prod
#print axioms ParityStoppingSharp.bernoulli_lower_nat
#print axioms ParityStoppingSharp.cycle_barrier_crosses_half
#print axioms ParityStoppingSharp.prefix_barrier_crosses_half
#print axioms ParityStoppingSharp.combined_smin_barrier
#print axioms ParityStoppingSharp.sharp_budget_separation_margin
#print axioms ParityStoppingSharp.c_seq_strict_decreasing
#print axioms ParityStoppingSharp.a_seq_increasing
#print axioms ParityStoppingSharp.pow_one_add_two_div_lt_eight
#print axioms ParityStoppingSharp.bigR_sharp_sufficient
#print axioms ParityStoppingSharp.bigR_sharp_strict_dominates_fijalkow
#print axioms ParityStoppingSharp.lt_step_of_below_sharp
#print axioms ParityStoppingSharp.step_lt_of_above_sharp
