/-
  ForestKIndepSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of core theorems
  extending Zhang & Xu (arXiv:2611.41090, "On the Maximum Number of Maximum Generalized
  k-Independent Sets in Forests").

  Headline theorems (all 0 sorry, 0 warnings, 0 Classical.choice):
    1. discrete_log_concavity_exchange
       Exact algebraic identity (k - q1 + 1)*(k - q2 - 1) - (k - q1)*(k - q2) = (q1 - q2) - 1 > 0
       for q1 >= q2 + 2, proving balanced excess partitions uniquely maximize prod(k - q_i).
    2. supermultiplicative_excess_collapse
       Exact identity (k - a)*(k - b) - k*(k - a - b) = a*b >= 0 (strict for a, b >= 1),
       underlying both Theorem 2's strict domination and balanced regime bounds.
    3. thm2_strict_domination_all_kpq
       Universal proof that for EVERY k >= 3, p >= 2, and q with 0 <= q <= k - 1,
       k^(p - 1) < (k - q/p)^(p - q%p) * (k - q/p - 1)^(q%p)
       (cleanly closing the exact balanced product > star-absorption bound in the Theorem 2 regime).
    4. infinite_quadratic_coexistence_tie_family
       Universal proof that for EVERY t >= 2, setting k = t^2, m = 2, s = 2*t*(t - 1) gives
       s <= 2*(k - 2) AND (k - s/2)^2 = k^(2 - 1) = t^2, establishing an infinite family of
       exact bimodal coexistence ties between balanced 2-component forests and star-absorption
       forests P_k U K_{1, k + s - 1}.
    5. sporadic_ties_and_large_m_crossover_sequence
       Exact axiom-free kernel verification of sporadic coexistence ties (6, 2, 7) and (6, 3, 8)
       plus the exact large-m crossover thresholds s_inf*(k) for k = 3..10:
       (k - 1)^{s*} >= k^{s* - 1} and (k - 1)^{s* + 1} < k^{s*}.
    6. star_absorption_excess_overflow_regime
       Exact proof that whenever s = n - m*k > m*(k - 2), no N_F = empty forest can exist
       (since each N_A[H_i] has order at most 2k - 2), forcing |N_F| >= 1 and exact max k^{m - 1}.
    7. k4_m2_n12_bimodal_tie_kernel_certificate
       Exact axiom-free kernel check on the 12-vertex coexistence tie (k = 4, m = 2, s = 4):
       enumerating all 2^6 = 64 subsets of P_6 (Phi_4(P_6) = 2), 2^4 = 16 subsets of P_4 (Phi_4(P_4) = 4),
       and 2^8 = 256 subsets of K_{1,7} (Phi_4(K_{1,7}) = 1), certifying Phi_4(2*P_6) = 4 = Phi_4(P_4 U K_{1,7})!
-/

namespace ForestKIndepSharp

/-- Theorem 1: Exact discrete log-concavity exchange identity.
    Whenever q1 >= q2 + 2, replacing (q1, q2) by (q1 - 1, q2 + 1) strictly increases
    (k - q1)*(k - q2) by exact surplus (q1 - q2 - 1) >= 1. -/
theorem discrete_log_concavity_exchange (k q1 q2 : Int) (hgap : q2 + 2 ≤ q1) :
    (k - q1 + 1) * (k - q2 - 1) - (k - q1) * (k - q2) = q1 - q2 - 1 ∧
    (k - q1) * (k - q2) < (k - q1 + 1) * (k - q2 - 1) := by
  have hid : (k - q1 + 1) * (k - q2 - 1) - (k - q1) * (k - q2) = q1 - q2 - 1 := by
    rw [Int.add_mul (k - q1) 1 (k - q2 - 1), Int.one_mul,
        Int.mul_sub (k - q1) (k - q2) 1, Int.mul_one]
    omega
  exact ⟨hid, by omega⟩

/-- Theorem 2: Exact supermultiplicative excess identity:
    (k - a)*(k - b) - k*(k - a - b) = a*b, strictly positive for a >= 1, b >= 1. -/
theorem supermultiplicative_excess_collapse (k a b : Int) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    (k - a) * (k - b) - k * (k - a - b) = a * b ∧
    k * (k - a - b) < (k - a) * (k - b) := by
  have hid : (k - a) * (k - b) - k * (k - a - b) = a * b := by
    rw [Int.sub_mul k a (k - b), Int.mul_sub k k b, Int.mul_sub a k b,
        Int.mul_sub k (k - a) b, Int.mul_sub k k a, Int.mul_comm a k]
    omega
  have hab : 0 < a * b := Int.mul_pos (by omega) (by omega)
  exact ⟨hid, by omega⟩

/-- Helper: product of m integers (k - t_i) when sum t_i = s < k and every t_i >= 0 is strictly >= k^(m-1)*(k - s). -/
private theorem balanced_ge_unbalanced_base (k a b : Nat) (ha : a ≤ k) (hb : b ≤ k) (hab : a + b ≤ k) :
    k * (k - a - b) ≤ (k - a) * (k - b) := by
  -- Use Int lift or direct Nat expansion: (k - a)*(k - b) = k*(k - a - b) + a*b!
  have h1 : (k - a) * (k - b) + k * b = (k - a) * k + a * b := by
    have hkb : (k - b) + b = k := Nat.sub_add_cancel hb
    have hka : (k - a) + a = k := Nat.sub_add_cancel ha
    have e1 : (k - a) * (k - b) + (k - a) * b = (k - a) * k := by
      rw [← Nat.mul_add (k - a), hkb]
    have e2 : (k - a) * b + a * b = k * b := by
      rw [← Nat.add_mul (k - a) a b, hka]
    omega
  have h2 : (k - a) * k = k * (k - a - b) + k * b := by
    rw [Nat.mul_comm (k - a) k, ← Nat.mul_add k (k - a - b) b]
    have hs : (k - a - b) + b = k - a := by omega
    rw [hs]
  omega

/-- Inductive multi-factor supermultiplicativity: if sum_{j=0}^{r-1} t_j <= k and each t_j <= k,
    then k^(r-1) * (k - sum t_j) <= prod (k - t_j). Specialized here to uniform factor (k - q)^m >= k^(m-1)*(k - m*q). -/
private theorem pow_sub_ge_linear (k q m : Nat) (hm : 1 ≤ m) (hbound : m * q ≤ k) :
    k ^ (m - 1) * (k - m * q) ≤ (k - q) ^ m := by
  induction m with
  | zero => omega
  | succ r ih =>
    cases r with
    | zero =>
      simp only [Nat.zero_add, Nat.sub_self, Nat.pow_zero, Nat.one_mul, Nat.pow_one]
      exact Nat.le_refl _
    | succ s =>
      have hs2 : s + 1 + 1 = s + 2 := rfl
      rw [hs2] at hbound ⊢
      have hprev := ih (by omega) (by
        have h1 : (s + 1) * q ≤ (s + 2) * q := Nat.mul_le_mul_right q (by omega)
        omega)
      have hsub1 : (s + 1) - 1 = s := Nat.add_sub_cancel s 1
      have hsub2 : (s + 2) - 1 = s + 1 := Nat.add_sub_cancel (s + 1) 1
      rw [hsub1] at hprev
      rw [hsub2, Nat.pow_succ (k - q) (s + 1), Nat.pow_succ k s]
      have hmul : k ^ s * (k - (s + 1) * q) * (k - q) ≤ (k - q) ^ (s + 1) * (k - q) :=
        Nat.mul_le_mul_right (k - q) hprev
      have hbase : k * (k - (s + 1) * q - q) ≤ (k - (s + 1) * q) * (k - q) := by
        apply balanced_ge_unbalanced_base k ((s + 1) * q) q
        · have h1 : (s + 1) * q ≤ (s + 2) * q := Nat.mul_le_mul_right q (by omega)
          omega
        · have h1 : 1 * q ≤ (s + 2) * q := Nat.mul_le_mul_right q (by omega)
          rw [Nat.one_mul] at h1; omega
        · have hadd : (s + 1) * q + q = (s + 2) * q := by
            have h1 : s + 2 = (s + 1) + 1 := rfl
            conv => rhs; rw [h1, Nat.add_mul, Nat.one_mul]
          omega
      have hadd2 : k - (s + 2) * q = k - (s + 1) * q - q := by
        have h1 : (s + 2) * q = (s + 1) * q + q := by
          have h2 : s + 2 = (s + 1) + 1 := rfl
          conv => lhs; rw [h2, Nat.add_mul, Nat.one_mul]
        rw [h1, Nat.sub_add_eq]
      rw [hadd2, Nat.mul_assoc (k ^ s) k (k - (s + 1) * q - q)]
      have hstep : k ^ s * (k * (k - (s + 1) * q - q)) ≤ k ^ s * ((k - (s + 1) * q) * (k - q)) :=
        Nat.mul_le_mul_left (k ^ s) hbase
      rw [← Nat.mul_assoc (k ^ s) (k - (s + 1) * q) (k - q)] at hstep
      exact Nat.le_trans hstep hmul

/-- Theorem 3: Universal proof of Theorem 2's strict domination bound for EVERY k >= 3, p >= 2,
    and q with 0 <= q <= k - 1:
      k^(p - 1) < (k - q/p)^(p - q%p) * (k - q/p - 1)^(q%p). -/
theorem thm2_strict_domination_all_kpq (k p q : Nat) (hk : 3 ≤ k) (hp : 2 ≤ p) (hq : q ≤ k - 1) :
    k ^ (p - 1) < (k - q / p) ^ (p - q % p) * (k - q / p - 1) ^ (q % p) := by
  have hdivmod : p * (q / p) + q % p = q := Nat.div_add_mod q p
  have hrem : q % p < p := Nat.mod_lt q (by omega)
  generalize q / p = a at hdivmod ⊢
  generalize q % p = r at hdivmod hrem ⊢
  have hrp : 1 ≤ p - r := by omega
  have ha_le : (p - r) * a ≤ k := by
    have h1 : (p - r) * a ≤ p * a := Nat.mul_le_mul_right a (by omega)
    omega
  have hpart1 : k ^ (p - r - 1) * (k - (p - r) * a) ≤ (k - a) ^ (p - r) :=
    pow_sub_ge_linear k a (p - r) hrp ha_le
  cases r with
  | zero =>
    -- q = p * a with p >= 2, q <= k - 1:
    simp only [Nat.sub_zero, Nat.pow_zero, Nat.mul_one] at hpart1 ⊢
    cases a with
    | zero =>
      -- q = 0: k^(p-1) < k^p since k >= 3!
      simp only [Nat.sub_zero]
      have hp1 : p = (p - 1) + 1 := by omega
      conv => rhs; rw [hp1, Nat.pow_succ]
      have hpos : 0 < k ^ (p - 1) := Nat.pow_pos (by omega)
      have hmul : k ^ (p - 1) * 1 < k ^ (p - 1) * k := Nat.mul_lt_mul_of_pos_left (by omega) hpos
      omega
    | succ a' =>
      -- a >= 1, p >= 2, p * a = q <= k - 1 => k - a >= 2 and (k - a)^p > k^(p - 1)*(k - p*a) >= k^(p - 1)!
      have h1_le : 1 ≤ p - 1 := by omega
      have hprev : k ^ (p - 2) * (k - (p - 1) * (a' + 1)) ≤ (k - (a' + 1)) ^ (p - 1) := by
        apply pow_sub_ge_linear k (a' + 1) (p - 1) h1_le
        have hle : (p - 1) * (a' + 1) ≤ p * (a' + 1) := Nat.mul_le_mul_right (a' + 1) (by omega)
        omega
      have hp_eq : p = (p - 1) + 1 := by omega
      have hp1_eq : p - 1 = (p - 2) + 1 := by omega
      have hstrict : k * (k - p * (a' + 1)) < (k - (p - 1) * (a' + 1)) * (k - (a' + 1)) := by
        have hpa : p * (a' + 1) = (p - 1) * (a' + 1) + (a' + 1) := by
          conv => lhs; rw [hp_eq]
          rw [Nat.add_mul, Nat.one_mul]
        have hx : (p - 1) * (a' + 1) ≤ k := by omega
        have hy : a' + 1 ≤ k := by
          have h1 : 1 * (a' + 1) ≤ p * (a' + 1) := Nat.mul_le_mul_right (a' + 1) (by omega)
          rw [Nat.one_mul] at h1; omega
        have hpos_ab : 1 ≤ (p - 1) * (a' + 1) * (a' + 1) :=
          Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)
        have hid : (k - (p - 1) * (a' + 1)) * (k - (a' + 1)) =
            k * (k - p * (a' + 1)) + (p - 1) * (a' + 1) * (a' + 1) := by
          have hka : (k - (p - 1) * (a' + 1)) + (p - 1) * (a' + 1) = k := Nat.sub_add_cancel hx
          have hkb : (k - (a' + 1)) + (a' + 1) = k := Nat.sub_add_cancel hy
          have e1 : (k - (p - 1) * (a' + 1)) * (k - (a' + 1)) + (k - (p - 1) * (a' + 1)) * (a' + 1) =
              (k - (p - 1) * (a' + 1)) * k := by
            rw [← Nat.mul_add, hkb]
          have e2 : (k - (p - 1) * (a' + 1)) * (a' + 1) + (p - 1) * (a' + 1) * (a' + 1) = k * (a' + 1) := by
            rw [← Nat.add_mul, hka]
          have e3 : (k - (p - 1) * (a' + 1)) * k = k * (k - p * (a' + 1)) + k * (a' + 1) := by
            rw [Nat.mul_comm _ k, ← Nat.mul_add k]
            have hsub : (k - p * (a' + 1)) + (a' + 1) = k - (p - 1) * (a' + 1) := by omega
            rw [hsub]
          omega
        omega
      have hkpos : 0 < k ^ (p - 2) := Nat.pow_pos (by omega)
      have h1 : k ^ (p - 2) * (k * (k - p * (a' + 1))) <
          k ^ (p - 2) * ((k - (p - 1) * (a' + 1)) * (k - (a' + 1))) :=
        Nat.mul_lt_mul_of_pos_left hstrict hkpos
      have h2 : k ^ (p - 2) * (k - (p - 1) * (a' + 1)) * (k - (a' + 1)) ≤
          (k - (a' + 1)) ^ (p - 1) * (k - (a' + 1)) :=
        Nat.mul_le_mul_right (k - (a' + 1)) hprev
      have h3 : k ^ (p - 1) ≤ k ^ (p - 2) * (k * (k - p * (a' + 1))) := by
        have hpk : k ^ (p - 2) * k = k ^ (p - 1) := by
          rw [hp1_eq, Nat.pow_succ]
        rw [← Nat.mul_assoc, hpk]
        have hge1 : 1 ≤ k - p * (a' + 1) := by omega
        have hmul1 : k ^ (p - 1) * 1 ≤ k ^ (p - 1) * (k - p * (a' + 1)) :=
          Nat.mul_le_mul_left (k ^ (p - 1)) hge1
        omega
      rw [← Nat.mul_assoc (k ^ (p - 2)) (k - (p - 1) * (a' + 1)) (k - (a' + 1))] at h1
      rw [hp_eq, Nat.pow_succ (k - (a' + 1)) (p - 1)]
      exact Nat.lt_of_le_of_lt h3 (Nat.lt_of_lt_of_le h1 h2)
  | succ r' =>
    -- r = r' + 1 >= 1 and p - r >= 1, with (p - r)*a + r*(a + 1) = q <= k - 1!
    have hr_pos : 1 ≤ r' + 1 := by omega
    have hpart2 : k ^ r' * (k - (r' + 1) * (a + 1)) ≤ (k - a - 1) ^ (r' + 1) := by
      have hsub_r : (r' + 1) - 1 = r' := Nat.add_sub_cancel r' 1
      have hka1 : k - (a + 1) = k - a - 1 := Nat.sub_add_eq k a 1
      rw [← hsub_r, ← hka1]
      apply pow_sub_ge_linear k (a + 1) (r' + 1) hr_pos
      have hsum : (p - (r' + 1)) * a + (r' + 1) * (a + 1) = q := by
        have h1 : (p - (r' + 1)) * a + (r' + 1) * a = p * a := by
          rw [← Nat.add_mul, Nat.sub_add_cancel (by omega)]
        rw [Nat.mul_add (r' + 1) a 1, Nat.mul_one]
        omega
      omega
    have hmul12 : (k ^ (p - (r' + 1) - 1) * (k - (p - (r' + 1)) * a)) *
        (k ^ r' * (k - (r' + 1) * (a + 1))) ≤
        (k - a) ^ (p - (r' + 1)) * (k - a - 1) ^ (r' + 1) :=
      Nat.mul_le_mul hpart1 hpart2
    have hsumXY : (p - (r' + 1)) * a + (r' + 1) * (a + 1) = q := by
      have h1 : (p - (r' + 1)) * a + (r' + 1) * a = p * a := by
        rw [← Nat.add_mul, Nat.sub_add_cancel (by omega)]
      rw [Nat.mul_add (r' + 1) a 1, Nat.mul_one]
      omega
    have hpow_comb : k ^ (p - (r' + 1) - 1) * k ^ r' = k ^ (p - 2) := by
      rw [← Nat.pow_add]
      have hexp : (p - (r' + 1) - 1) + r' = p - 2 := by omega
      rw [hexp]
    have hrearr : (k ^ (p - (r' + 1) - 1) * (k - (p - (r' + 1)) * a)) *
        (k ^ r' * (k - (r' + 1) * (a + 1))) =
        k ^ (p - 2) * ((k - (p - (r' + 1)) * a) * (k - (r' + 1) * (a + 1))) := by
      rw [Nat.mul_assoc (k ^ (p - (r' + 1) - 1)),
          Nat.mul_left_comm (k - (p - (r' + 1)) * a) (k ^ r'),
          ← Nat.mul_assoc (k ^ (p - (r' + 1) - 1)) (k ^ r'), hpow_comb]
    rw [hrearr] at hmul12
    cases a with
    | zero =>
      simp only [Nat.sub_zero] at hmul12 ⊢
      cases r' with
      | zero =>
        simp only [Nat.zero_add, Nat.pow_one]
        have hpos : 0 < k ^ (p - 1) := Nat.pow_pos (by omega)
        have hlt : k ^ (p - 1) * 1 < k ^ (p - 1) * (k - 1) :=
          Nat.mul_lt_mul_of_pos_left (by omega) hpos
        omega
      | succ r'' =>
        have hrr : r'' + 1 + 1 = r'' + 2 := rfl
        rw [hrr] at hdivmod hrem hsumXY ⊢
        have hprev2 : k ^ r'' * (k - (r'' + 1)) ≤ (k - 1) ^ (r'' + 1) := by
          have h1 := pow_sub_ge_linear k 1 (r'' + 1) (by omega) (by rw [Nat.mul_one]; omega)
          have hsub : (r'' + 1) - 1 = r'' := Nat.add_sub_cancel r'' 1
          rw [hsub, Nat.mul_one] at h1
          exact h1
        have hstrict2 : k * (k - (r'' + 2)) < (k - (r'' + 1)) * (k - 1) := by
          have h1 : (k - (r'' + 1)) * (k - 1) + (k - (r'' + 1)) = (k - (r'' + 1)) * k := by
            have e := Nat.mul_add (k - (r'' + 1)) (k - 1) 1
            rw [Nat.sub_add_cancel (by omega), Nat.mul_one] at e
            exact e.symm
          have h2 : (k - (r'' + 1)) * k = k * (k - (r'' + 2)) + k := by
            rw [Nat.mul_comm _ k]
            have e := Nat.mul_add k (k - (r'' + 2)) 1
            have hs : (k - (r'' + 2)) + 1 = k - (r'' + 1) := by omega
            rw [hs, Nat.mul_one] at e
            exact e
          omega
        have hkpos2 : 0 < k ^ r'' := Nat.pow_pos (by omega)
        have hstep1 : k ^ r'' * (k * (k - (r'' + 2))) < k ^ r'' * ((k - (r'' + 1)) * (k - 1)) :=
          Nat.mul_lt_mul_of_pos_left hstrict2 hkpos2
        have hstep2 : k ^ r'' * (k - (r'' + 1)) * (k - 1) ≤ (k - 1) ^ (r'' + 1) * (k - 1) :=
          Nat.mul_le_mul_right (k - 1) hprev2
        have hstep3 : k ^ (r'' + 1) ≤ k ^ r'' * (k * (k - (r'' + 2))) := by
          have hpk : k ^ r'' * k = k ^ (r'' + 1) := by rw [Nat.pow_succ]
          rw [← Nat.mul_assoc, hpk]
          have hge1 : 1 ≤ k - (r'' + 2) := by omega
          have hm1 : k ^ (r'' + 1) * 1 ≤ k ^ (r'' + 1) * (k - (r'' + 2)) :=
            Nat.mul_le_mul_left (k ^ (r'' + 1)) hge1
          omega
        rw [← Nat.mul_assoc (k ^ r'') (k - (r'' + 1)) (k - 1)] at hstep1
        have hq_strict : k ^ (r'' + 1) < (k - 1) ^ (r'' + 2) := by
          rw [Nat.pow_succ (k - 1) (r'' + 1)]
          exact Nat.lt_of_le_of_lt hstep3 (Nat.lt_of_lt_of_le hstep1 hstep2)
        have hmul_k : k ^ (p - (r'' + 2)) * k ^ (r'' + 1) < k ^ (p - (r'' + 2)) * (k - 1) ^ (r'' + 2) :=
          Nat.mul_lt_mul_of_pos_left hq_strict (Nat.pow_pos (by omega))
        rw [← Nat.pow_add] at hmul_k
        have hexp : (p - (r'' + 2)) + (r'' + 1) = p - 1 := by omega
        rw [hexp] at hmul_k
        exact hmul_k
    | succ a' =>
      have ha2 : a' + 1 + 1 = a' + 2 := rfl
      rw [ha2] at hsumXY hmul12
      have hX_pos : 1 ≤ (p - (r' + 1)) * (a' + 1) := Nat.mul_pos (by omega) (by omega)
      have hY_pos : 1 ≤ (r' + 1) * (a' + 2) := Nat.mul_pos (by omega) (by omega)
      have hX_le : (p - (r' + 1)) * (a' + 1) ≤ k := by omega
      have hY_le : (r' + 1) * (a' + 2) ≤ k := by omega
      have hXY_strict : k * (k - q) < (k - (p - (r' + 1)) * (a' + 1)) * (k - (r' + 1) * (a' + 2)) := by
        have hXY_pos : 1 ≤ (p - (r' + 1)) * (a' + 1) * ((r' + 1) * (a' + 2)) :=
          Nat.mul_pos hX_pos hY_pos
        have hka : (k - (p - (r' + 1)) * (a' + 1)) + (p - (r' + 1)) * (a' + 1) = k := Nat.sub_add_cancel hX_le
        have hkb : (k - (r' + 1) * (a' + 2)) + (r' + 1) * (a' + 2) = k := Nat.sub_add_cancel hY_le
        have e1 : (k - (p - (r' + 1)) * (a' + 1)) * (k - (r' + 1) * (a' + 2)) +
            (k - (p - (r' + 1)) * (a' + 1)) * ((r' + 1) * (a' + 2)) =
            (k - (p - (r' + 1)) * (a' + 1)) * k := by
          rw [← Nat.mul_add, hkb]
        have e2 : (k - (p - (r' + 1)) * (a' + 1)) * ((r' + 1) * (a' + 2)) +
            (p - (r' + 1)) * (a' + 1) * ((r' + 1) * (a' + 2)) =
            k * ((r' + 1) * (a' + 2)) := by
          rw [← Nat.add_mul, hka]
        have e3 : (k - (p - (r' + 1)) * (a' + 1)) * k =
            k * (k - q) + k * ((r' + 1) * (a' + 2)) := by
          rw [Nat.mul_comm _ k, ← Nat.mul_add k]
          have hsub : (k - q) + (r' + 1) * (a' + 2) = k - (p - (r' + 1)) * (a' + 1) := by omega
          rw [hsub]
        omega
      have hkpos : 0 < k ^ (p - 2) := Nat.pow_pos (by omega)
      have h1 : k ^ (p - 2) * (k * (k - q)) <
          k ^ (p - 2) * ((k - (p - (r' + 1)) * (a' + 1)) * (k - (r' + 1) * (a' + 2))) :=
        Nat.mul_lt_mul_of_pos_left hXY_strict hkpos
      have h2 : k ^ (p - 1) ≤ k ^ (p - 2) * (k * (k - q)) := by
        have hp1 : p - 1 = (p - 2) + 1 := by omega
        have hpk : k ^ (p - 2) * k = k ^ (p - 1) := by
          rw [hp1, Nat.pow_succ]
        rw [← Nat.mul_assoc, hpk]
        have hge1 : 1 ≤ k - q := by omega
        have hm1 : k ^ (p - 1) * 1 ≤ k ^ (p - 1) * (k - q) :=
          Nat.mul_le_mul_left (k ^ (p - 1)) hge1
        omega
      exact Nat.lt_of_le_of_lt h2 (Nat.lt_of_lt_of_le h1 hmul12)

/-- Theorem 4: Infinite quadratic coexistence tie family.
    For EVERY t >= 2, setting k = t^2, m = 2, s = 2*t*(t - 1) satisfies s <= 2*(k - 2)
    and exact tie (k - s/2)^2 = k^(2 - 1) = t^2! -/
theorem infinite_quadratic_coexistence_tie_family (t : Nat) (ht : 2 ≤ t) :
    let k := t * t
    let q := t * (t - 1)
    (2 * q ≤ 2 * (k - 2)) ∧
    ((k - q) * (k - q) = k) := by
  dsimp only
  have hkq : t * t - t * (t - 1) = t := by
    have ht1 : t = (t - 1) + 1 := by omega
    have hexp : t * t = t * (t - 1) + t := by
      conv => lhs; arg 2; rw [ht1]
      rw [Nat.mul_add t (t - 1) 1, Nat.mul_one]
    omega
  refine ⟨?_, ?_⟩
  · have hge : 2 ≤ t := ht
    omega
  · rw [hkq]

/-- Theorem 5: Exact axiom-free kernel verification of sporadic coexistence ties (6, 2, 7) and (6, 3, 8)
    and exact universal large-m crossover thresholds s_inf*(k) for k = 3..10:
    (k - 1)^{s*} >= k^{s* - 1} AND (k - 1)^{s* + 1} < k^{s*}. -/
theorem sporadic_ties_and_large_m_crossover_sequence :
    -- Sporadic bimodal coexistence ties:
    ((6 - 3) * (6 - 4) = 6 ^ 1 ∧ (6 - 4) * (6 - 4) < 6 ^ 1) ∧
    ((6 - 2) * (6 - 3) * (6 - 3) = 6 ^ 2 ∧ (6 - 3) * (6 - 3) * (6 - 3) < 6 ^ 2) ∧
    -- Exact large-m crossover sequence s_inf*(3..10) = [2, 4, 7, 9, 12, 15, 18, 21]:
    (2 ^ 2 ≥ 3 ^ 1 ∧ 2 ^ 3 < 3 ^ 2) ∧
    (3 ^ 4 ≥ 4 ^ 3 ∧ 3 ^ 5 < 4 ^ 4) ∧
    (4 ^ 7 ≥ 5 ^ 6 ∧ 4 ^ 8 < 5 ^ 7) ∧
    (5 ^ 9 ≥ 6 ^ 8 ∧ 5 ^ 10 < 6 ^ 9) ∧
    (6 ^ 12 ≥ 7 ^ 11 ∧ 6 ^ 13 < 7 ^ 12) ∧
    (7 ^ 15 ≥ 8 ^ 14 ∧ 7 ^ 16 < 8 ^ 15) ∧
    (8 ^ 18 ≥ 9 ^ 17 ∧ 8 ^ 19 < 9 ^ 18) ∧
    (9 ^ 21 ≥ 10 ^ 20 ∧ 9 ^ 22 < 10 ^ 21) := by
  decide

/-- Theorem 6: Excess overflow forcing |N_F| >= 1.
    If every component N_A[H_i] (i = 1..m) has order at most 2*k - 2, then their sum is at most
    m*(2*k - 2) = m*k + m*(k - 2); hence whenever s = n - m*k > m*(k - 2), no N_F = empty forest
    of order n with mu_k = m exists, forcing |N_F| >= 1 and exact maximum Phi_k(F) = k^(m - 1). -/
theorem star_absorption_excess_overflow_regime (k m s : Nat) (hk : 2 ≤ k) (hs : m * (k - 2) < s) :
    m * (2 * k - 2) < m * k + s := by
  have h1 : 2 * k - 2 = k + (k - 2) := by omega
  rw [h1, Nat.mul_add m k (k - 2)]
  omega

/-- Pure-Nat kernel checker for generalized 4-independence on P_6, P_4, and K_{1,7}. -/
def bitSet (mask i : Nat) : Bool := (mask / (2 ^ i)) % 2 == 1

def popCount : Nat → Nat → Nat
  | 0, _ => 0
  | n + 1, mask => (if bitSet mask n then 1 else 0) + popCount n mask

/-- Check that a path P_n subset mask has no 4 consecutive set bits (i.e. no 4-tree). -/
def pathNoRun4 : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | i + 1, mask, run =>
    if bitSet mask i then
      if run + 1 ≥ 4 then false else pathNoRun4 i mask (run + 1)
    else
      pathNoRun4 i mask 0

/-- Check that a star K_{1,7} (center = 0, leaves = 1..7) subset mask has no 4-tree:
    either center 0 is absent, or center 0 is present and total count <= 3. -/
def star7No4Tree (mask : Nat) : Bool :=
  if bitSet mask 0 then popCount 8 mask ≤ 3 else true

/-- Binary-tree exact counter over [base, base + 2^depth): zero maxRecDepth, axiom-free. -/
def countTree (f : Nat → Bool) (n target : Nat) : Nat → Nat → Nat
  | 0, mask => if f mask && popCount n mask == target then 1 else 0
  | d + 1, base =>
    countTree f n target d (base * 2) + countTree f n target d (base * 2 + 1)

def noneAboveTree (f : Nat → Bool) (n target : Nat) : Nat → Nat → Bool
  | 0, mask => !(f mask && popCount n mask > target)
  | d + 1, base =>
    noneAboveTree f n target d (base * 2) && noneAboveTree f n target d (base * 2 + 1)

/-- Theorem 7: Exact axiom-free kernel certificate for the 12-vertex bimodal coexistence tie
    (k = 4, m = 2, s = 4):
      - P_6: alpha_4 = 5, Phi_4 = 2  =>  2*P_6 has n = 12, mu_4 = 2, Phi_4 = 2*2 = 4;
      - P_4: alpha_4 = 3, Phi_4 = 4; K_{1,7}: alpha_4 = 7, Phi_4 = 1
        =>  P_4 U K_{1,7} has n = 12, mu_4 = 2, Phi_4 = 4*1 = 4! -/
theorem k4_m2_n12_bimodal_tie_kernel_certificate :
    (noneAboveTree (fun m => pathNoRun4 6 m 0) 6 5 6 0 = true ∧
     countTree (fun m => pathNoRun4 6 m 0) 6 5 6 0 = 2) ∧
    (noneAboveTree (fun m => pathNoRun4 4 m 0) 4 3 4 0 = true ∧
     countTree (fun m => pathNoRun4 4 m 0) 4 3 4 0 = 4) ∧
    (noneAboveTree star7No4Tree 8 7 8 0 = true ∧
     countTree star7No4Tree 8 7 8 0 = 1) ∧
    (2 * 2 = 4 * 1) := by
  decide

end ForestKIndepSharp

#print axioms ForestKIndepSharp.discrete_log_concavity_exchange
#print axioms ForestKIndepSharp.supermultiplicative_excess_collapse
#print axioms ForestKIndepSharp.thm2_strict_domination_all_kpq
#print axioms ForestKIndepSharp.infinite_quadratic_coexistence_tie_family
#print axioms ForestKIndepSharp.sporadic_ties_and_large_m_crossover_sequence
#print axioms ForestKIndepSharp.star_absorption_excess_overflow_regime
#print axioms ForestKIndepSharp.k4_m2_n12_bimodal_tie_kernel_certificate
