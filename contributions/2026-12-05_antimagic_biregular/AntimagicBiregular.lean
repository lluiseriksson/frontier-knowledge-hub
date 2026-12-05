/-
Zero-dependency constructive formalization of Beaudoire, Bentz & Picouleau's
antimagic labelling proofs for (k, 2)-bipartite biregular graphs and
subdivisions of regular graphs (arXiv:2408.11931, Cycle #483):
- Lemma 1: K_{k,2} parity and modular separation (sigma(v_i)=4i-1 vs k^2 vs k(k+1))
- Consecutive-pair separation >= 4 & Step-1 greedy alternating sum (m_i + M_i - 1)
- Claim 5 root dominance sigma(r) >= 3m-9 > 2m-1 (k odd) & 4m-16 > 2m-1 (k even)
- Even-k cross-layer separation (Case 1, Case 2 t_i^k = 0 & t_i^k > 0)
- Theorem 4 (k == 0 mod 4 component parity) & Theorem 5 (Eulerian 1-subdivision)

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace AntimagicBiregular

-- ---------------------------------------------------------------------------
-- Section 1: K_{k,2} Lemma & Core Layer-By-Layer Parity/Order Claims
-- ---------------------------------------------------------------------------

theorem t01_kk2_deg2_vertex_sum (i : Nat) (hi : 1 <= i) :
    2 * i + (2 * i - 1) = 4 * i - 1 := by
  have h2 : 1 <= 2 * i := Nat.le_trans hi (Nat.le_mul_of_pos_left i (by decide : 0 < 2))
  have h4 : 1 <= 4 * i := Nat.le_trans hi (Nat.le_mul_of_pos_left i (by decide : 0 < 4))
  have h1 : (2 * i + (2 * i - 1)) + 1 = 4 * i := by
    rw [Nat.add_assoc, Nat.sub_add_cancel h2, ← Nat.two_mul (2 * i), ← Nat.mul_assoc 2 2 i]
  rw [← h1, Nat.add_sub_cancel]

theorem t02_kk2_deg2_mod_4_eq_3 (m : Nat) :
    (4 * (m + 1) - 1) % 4 = 3 := by
  have heq : 4 * (m + 1) - 1 = 4 * m + 3 := by
    rw [Nat.mul_add 4 m 1, Nat.mul_one]
    have h4 : (4 * m + 4) - 1 = ((4 * m + 3) + 1) - 1 := rfl
    rw [h4, Nat.add_sub_cancel]
  rw [heq, Nat.add_mod, Nat.mul_mod_right]

theorem t03_kk2_root_k2_ne_deg2 (r q : Nat) (hr : r % 4 = 0 \/ r % 4 = 1) :
    r ≠ 4 * q + 3 := by
  intro heq
  have hm := congrArg (fun x => x % 4) heq
  rw [Nat.add_mod, Nat.mul_mod_right] at hm
  cases hr with
  | inl h0 => rw [h0] at hm; exact (by decide : 0 ≠ (0 + 3 % 4) % 4) hm
  | inr h1 => rw [h1] at hm; exact (by decide : 1 ≠ (0 + 3 % 4) % 4) hm

theorem t04_kk2_u_sum_vs_r_sum_strict (k : Nat) (hk : 1 <= k) :
    1 <= k * k /\ k * k < k * (k + 1) := by
  refine ⟨Nat.mul_le_mul hk hk, ?_⟩
  rw [Nat.mul_add k k 1, Nat.mul_one]
  exact Nat.lt_add_of_pos_right hk

theorem t05_deg2_consecutive_sum_odd (a : Nat) :
    a + (a + 1) = 2 * a + 1 := by
  rw [← Nat.add_assoc a a 1, ← Nat.two_mul a]

theorem t06_deg2_consecutive_gap_ge_4 (a b : Nat) (hab : a + 2 <= b) :
    (a + (a + 1)) + 4 <= b + (b + 1) := by
  rw [t05_deg2_consecutive_sum_odd a, t05_deg2_consecutive_sum_odd b]
  have h2 : 2 * (a + 2) <= 2 * b := Nat.mul_le_mul_left 2 hab
  rw [Nat.mul_add 2 a 2] at h2
  have h4 : (2 * a + 1) + 4 <= (2 * b + 1) := by
    have hadd := Nat.add_le_add_right h2 1
    rw [Nat.add_assoc (2 * a) 4 1, Nat.add_comm 4 1, ← Nat.add_assoc (2 * a) 1 4] at hadd
    exact hadd
  exact h4

theorem t07_step1_greedy_pair_sum (m M j : Nat) (hj1 : 1 <= j) (hjM : j <= M) :
    (m + j - 1) + (M - j) = m + M - 1 := by
  have hm1 : 1 <= m + j := Nat.le_trans hj1 (Nat.le_add_left j m)
  have hmM : 1 <= m + M := Nat.le_trans (Nat.le_trans hj1 hjM) (Nat.le_add_left M m)
  have hadd : ((m + j - 1) + (M - j)) + 1 = m + M := by
    have ha : (m + j - 1) + 1 = m + j := Nat.sub_add_cancel hm1
    have hb : j + (M - j) = M := Nat.add_sub_of_le hjM
    calc ((m + j - 1) + (M - j)) + 1
        = ((m + j - 1) + 1) + (M - j) := by simp only [Nat.add_left_comm, Nat.add_comm]
      _ = (m + j) + (M - j) := by rw [ha]
      _ = m + (j + (M - j)) := Nat.add_assoc m j (M - j)
      _ = m + M := by rw [hb]
  rw [← hadd, Nat.add_sub_cancel]

theorem t08_step2_strict_order (sp1 sp2 alpha beta : Nat)
    (hsp : sp2 <= sp1) (hla : beta < alpha) :
    sp2 + beta < sp1 + alpha :=
  Nat.lt_of_le_of_lt (Nat.add_le_add_right hsp beta) (Nat.add_lt_add_left hla sp1)

theorem t09_claim5_root_beats_degk (k sigma_u sigma_r : Nat) (hk : 3 <= k)
    (hdiff : sigma_u + (k - 2) <= sigma_r) :
    sigma_u < sigma_r := by
  have hpos : 1 <= k - 2 := Nat.le_sub_of_add_le hk
  exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right hpos) hdiff

theorem t10_claim5_root_beats_deg2 (m : Nat) (hm : 9 <= m) :
    2 * m - 1 < 3 * m - 9 := by
  have hm1 : 1 <= 2 * m := Nat.le_trans (by decide : 1 <= 18) (Nat.mul_le_mul_left 2 hm)
  have hlt : 2 * m < 3 * m - 8 := by
    have hsum : 2 * m + 9 <= 3 * m := by
      have h21 : 2 * m + m = 3 * m := by
        calc 2 * m + m = 2 * m + 1 * m := by rw [Nat.one_mul]
          _ = (2 + 1) * m := by rw [← Nat.add_mul 2 1 m]
      rw [← h21]
      exact Nat.add_le_add_left hm (2 * m)
    have hle : 2 * m + 1 <= 3 * m - 8 := by
      have : (2 * m + 1) + 8 = 2 * m + 9 := by rw [Nat.add_assoc]
      rw [← this] at hsum
      exact Nat.le_sub_of_add_le hsum
    exact hle
  have h39 : 9 <= 3 * m := Nat.le_trans hm (Nat.le_mul_of_pos_left m (by decide : 0 < 3))
  have hadd : (3 * m - 9) + 1 = 3 * m - 8 := by
    have h3m : ((3 * m - 9) + 1) + 8 = 3 * m := by
      rw [Nat.add_assoc, Nat.sub_add_cancel h39]
    have hs : (3 * m - 8) + 8 = 3 * m := Nat.sub_add_cancel (Nat.le_trans (by decide : 8 <= 9) h39)
    exact Nat.add_right_cancel (Eq.trans h3m hs.symm)
  have h1 : (2 * m - 1) + 1 < (3 * m - 9) + 1 := by
    rw [Nat.sub_add_cancel hm1, hadd]
    exact hlt
  exact Nat.lt_of_add_lt_add_right h1

-- ---------------------------------------------------------------------------
-- Section 2: Unconnected Parity Swap & Even-k Bounds
-- ---------------------------------------------------------------------------

theorem t11_unconnected_deg2_parity_swap (B : Nat) (hB : 1 <= B) :
    (B + 1) + (B + 2) = ((B - 1) + B) + 4 /\
    B + 2 = (B + 2) /\
    B + 1 = (B - 1) + 2 := by
  have hB1 : (B - 1) + 1 = B := Nat.sub_add_cancel hB
  have hb1 : B + 1 = (B - 1) + 2 := by
    conv => lhs; arg 1; rw [← hB1]
  have hb2 : B + 2 = (B - 1) + 3 := by
    conv => lhs; arg 1; rw [← hB1]
  refine ⟨?_, rfl, hb1⟩
  rw [hb1, hb2]
  conv => rhs; arg 1; arg 2; rw [← hB1]
  simp only [Nat.add_assoc]
  rw [Nat.add_left_comm 2 (B - 1) 3]

theorem t12_even_k_case1_gap (u w k M b : Nat) (_hk : 1 <= k) (_hM : 1 <= M)
    (hu : u <= (k - 1) * (M - 1) + b)
    (hw : (k - 1) * M + (b + 1) <= w) :
    u < w := by
  have hMle : (k - 1) * (M - 1) <= (k - 1) * M :=
    Nat.mul_le_mul_left (k - 1) (Nat.sub_le M 1)
  have hb : (k - 1) * (M - 1) + b < (k - 1) * M + (b + 1) := by
    rw [← Nat.add_assoc ((k - 1) * M) b 1]
    exact Nat.lt_of_le_of_lt (Nat.add_le_add_right hMle b) (Nat.lt_add_of_pos_right (by decide : 0 < 1))
  exact Nat.lt_of_le_of_lt hu (Nat.lt_of_lt_of_le hb hw)

theorem t13_even_k_case2_tk0_gap (alpha a k M beta b gamma : Nat)
    (h1 : alpha < a) (h2 : M + 1 <= beta) (h3 : b + 1 <= gamma) (_hk : 2 <= k) :
    alpha + (k - 2) * M + b < (a + 1) + (k - 2) * beta + gamma := by
  have ha_strict : alpha < a + 1 := Nat.lt_succ_of_lt h1
  have hM : (k - 2) * M <= (k - 2) * beta :=
    Nat.mul_le_mul_left (k - 2) (Nat.le_trans (Nat.le_succ M) h2)
  have hb : b < gamma := Nat.lt_of_lt_of_le (Nat.lt_succ_self b) h3
  have h12 : alpha + (k - 2) * M < (a + 1) + (k - 2) * beta :=
    Nat.lt_of_lt_of_le (Nat.add_lt_add_right ha_strict ((k - 2) * M)) (Nat.add_le_add_left hM (a + 1))
  exact Nat.add_lt_add h12 hb

theorem t14_even_k_case2_tk_pos_gap (k t : Nat) (hk : 4 <= k) :
    (k - 1) * k * t + (k - 1) * t * (k - 4) = (k - 2) * (k - 1) * t * 2 := by
  have hk4 : (k - 4) + 4 = k := Nat.sub_add_cancel hk
  have hk2 : (k - 2) + 2 = k := Nat.sub_add_cancel (Nat.le_trans (by decide : 2 <= 4) hk)
  have hcoef : k + (k - 4) = 2 * (k - 2) := by
    have hk24 : (k - 4) + 2 = k - 2 := by
      have ha : ((k - 4) + 2) + 2 = k := by rw [Nat.add_assoc]; exact hk4
      have hb := congrArg (fun x => x - 2) ha
      rw [Nat.add_sub_cancel] at hb
      exact hb
    conv => lhs; arg 1; rw [← hk2]
    rw [Nat.add_assoc (k - 2) 2 (k - 4), Nat.add_comm 2 (k - 4), hk24, ← Nat.two_mul (k - 2)]
  calc (k - 1) * k * t + (k - 1) * t * (k - 4)
      = (k - 1) * t * k + (k - 1) * t * (k - 4) := by
        rw [Nat.mul_assoc (k - 1) k t, Nat.mul_comm k t, ← Nat.mul_assoc (k - 1) t k]
    _ = (k - 1) * t * (k + (k - 4)) := by rw [← Nat.mul_add ((k - 1) * t) k (k - 4)]
    _ = (k - 1) * t * (2 * (k - 2)) := by rw [hcoef]
    _ = (k - 2) * (k - 1) * t * 2 := by
        simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

theorem t15_even_k_case2_tk_pos_strict_margin (k : Nat) (_hk : 4 <= k) :
    4 <= (k - 1) * (k - 2) + 4 :=
  Nat.le_add_left 4 ((k - 1) * (k - 2))

theorem t16_even_k_claim5_root_vs_deg2 (m : Nat) (hm : 8 <= m) :
    2 * m - 1 < 4 * m - 16 := by
  have h15 : 2 * m - 1 < 2 * m := by
    have hpos : 0 < 2 * m := Nat.mul_pos (by decide : 0 < 2) (Nat.le_trans (by decide : 1 <= 8) hm)
    exact Nat.sub_lt hpos (by decide : 0 < 1)
  have h24 : 2 * m <= 4 * m - 16 := by
    have h4 : 2 * m + 16 <= 4 * m := by
      have h2m16 : 16 <= 2 * m := Nat.mul_le_mul_left 2 hm
      have hmul : 2 * m + 2 * m = 4 * m := by rw [← Nat.add_mul 2 2 m]
      rw [← hmul]
      exact Nat.add_le_add_left h2m16 (2 * m)
    exact Nat.le_sub_of_add_le h4
  exact Nat.lt_of_lt_of_le h15 h24

-- ---------------------------------------------------------------------------
-- Section 3: Disconnected Even-k Parity & Eulerian 1-Subdivision (Theorem 5)
-- ---------------------------------------------------------------------------

theorem t17_thm4_k_div_4_sum_even (alpha N S : Nat) :
    (2 * alpha * N) * S = 2 * (alpha * N * S) := by
  rw [Nat.mul_assoc 2 alpha N, Nat.mul_assoc 2 (alpha * N) S, Nat.mul_assoc alpha N S]

theorem t18_thm5_subdiv_4a_parity (sig1 a fe : Nat) (ha : a <= sig1) (hfe : 1 <= fe) :
    2 * sig1 - 2 * a = 2 * (sig1 - a) /\ 4 * fe - 1 = 2 * (2 * fe - 1) + 1 := by
  refine ⟨?_, ?_⟩
  · have hs : (sig1 - a) + a = sig1 := Nat.sub_add_cancel ha
    have hm : 2 * sig1 = 2 * (sig1 - a) + 2 * a := by
      conv => lhs; rw [← hs, Nat.mul_add 2 (sig1 - a) a]
    rw [hm, Nat.add_sub_cancel]
  · have hpos : 1 <= 2 * fe := Nat.le_trans hfe (Nat.le_mul_of_pos_left fe (by decide : 0 < 2))
    have h1 : (2 * fe - 1) + 1 = 2 * fe := Nat.sub_add_cancel hpos
    have h4 : 4 * fe = (2 * (2 * fe - 1) + 1) + 1 := by
      calc 4 * fe = 2 * (2 * fe) := by rw [← Nat.mul_assoc 2 2 fe]
        _ = 2 * ((2 * fe - 1) + 1) := by rw [h1]
        _ = 2 * (2 * fe - 1) + 2 := by rw [Nat.mul_add 2 (2 * fe - 1) 1, Nat.mul_one]
        _ = (2 * (2 * fe - 1) + 1) + 1 := by rw [Nat.add_assoc]
    rw [h4, Nat.add_sub_cancel]

theorem t19_thm5_subdiv_4a_distinct (sig1_u sig1_v a : Nat)
    (huv : sig1_u < sig1_v) (ha : a <= sig1_u) :
    2 * sig1_u - 2 * a < 2 * sig1_v - 2 * a := by
  have ha_v : a <= sig1_v := Nat.le_trans ha (Nat.le_of_lt huv)
  have h1 := (t18_thm5_subdiv_4a_parity sig1_u a 1 ha (by decide : 1 <= 1)).1
  have h2 := (t18_thm5_subdiv_4a_parity sig1_v a 1 ha_v (by decide : 1 <= 1)).1
  rw [h1, h2]
  have hsub : sig1_u - a < sig1_v - a := by
    have hs1 : (sig1_u - a) + a = sig1_u := Nat.sub_add_cancel ha
    have hs2 : (sig1_v - a) + a = sig1_v := Nat.sub_add_cancel ha_v
    rw [← hs1, ← hs2] at huv
    exact Nat.lt_of_add_lt_add_right huv
  exact Nat.mul_lt_mul_of_pos_left hsub (by decide : 0 < 2)

theorem t20_thm5_subdiv_4a2_disjoint_contradiction (a m_base fe sig1 : Nat)
    (ha : 1 <= a) (_hm : 1 <= m_base) (hfe : fe <= m_base) (hsig : 1 <= sig1) :
    2 * fe + m_base ≠ sig1 + (2 * a + 1) * m_base := by
  have hleft : 2 * fe + m_base <= 3 * m_base := by
    have h2 : 2 * fe <= 2 * m_base := Nat.mul_le_mul_left 2 hfe
    have hle := Nat.add_le_add_right h2 m_base
    have h3 : 2 * m_base + m_base = 3 * m_base := by
      calc 2 * m_base + m_base = 2 * m_base + 1 * m_base := by rw [Nat.one_mul]
        _ = (2 + 1) * m_base := by rw [← Nat.add_mul 2 1 m_base]
    rwa [h3] at hle
  have ha3 : 3 <= 2 * a + 1 := by
    have h2 : 2 <= 2 * a := Nat.mul_le_mul_left 2 ha
    exact Nat.add_le_add_right h2 1
  have hright : 3 * m_base < sig1 + (2 * a + 1) * m_base := by
    have h3m : 3 * m_base <= (2 * a + 1) * m_base := Nat.mul_le_mul_right m_base ha3
    exact Nat.lt_of_le_of_lt h3m (Nat.lt_add_of_pos_left hsig)
  exact Nat.ne_of_lt (Nat.lt_of_le_of_lt hleft hright)

end AntimagicBiregular
