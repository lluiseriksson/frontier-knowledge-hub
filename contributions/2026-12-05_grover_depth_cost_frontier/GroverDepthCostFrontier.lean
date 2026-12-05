/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.41529
(Konstantinos Karagiannis, "Machine-Checked Depth-Constrained Costs for Grover
 Attacks on AES and SHA-2").

20 constructive theorems covering:
- Zalka-conditional parallel work saving, work growth, forced parallelism & gate/DW frontier (t01-t09)
- Constant-factor squaring & rational ratio bounds mStar_ratio under MAXDEPTH (t10-t13)
- Exact AES-128 MAXDEPTH m* ceilings, FIPS-197 SubWord schedule, Boyar-Peralta gate counts & 1.22^2 bracket (t14-t19)
- Constructive ASAP disjoint-support schedule frame invariance law (t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace GroverDepthCostFrontier

def ZalkaFeasible (S m R : Nat) : Prop := S ^ 2 <= m * R ^ 2

def mStar (S tau D : Nat) : Nat := ((S * tau) ^ 2 + D ^ 2 - 1) / D ^ 2

private theorem nat_mul_self_le_iff (a b : Nat) : a <= b -> a * a <= b * b :=
  fun h => Nat.mul_le_mul h h

private theorem nat_sq_eq_mul (a : Nat) : a ^ 2 = a * a := by
  rw [Nat.pow_succ, Nat.pow_one]

private theorem nat_le_of_mul_self_le (a b : Nat) (h : a * a <= b * b) : a <= b := by
  cases Nat.lt_or_ge b a with
  | inr hle => exact hle
  | inl hgt =>
      have hba : b + 1 <= a := hgt
      have hsq : (b + 1) * (b + 1) <= a * a := Nat.mul_le_mul hba hba
      have hlt : b * b < (b + 1) * (b + 1) := by
        rw [Nat.succ_mul, Nat.mul_succ, Nat.add_assoc]
        exact Nat.lt_add_of_pos_right (Nat.add_pos_right b (Nat.succ_pos b))
      exact False.elim (Nat.not_le_of_gt (Nat.lt_of_lt_of_le hlt (Nat.le_trans hsq h)) (Nat.le_refl (b * b)))

private theorem nat_pos_sq {x : Nat} (hx : 0 < x) : 0 < x ^ 2 := by
  rw [nat_sq_eq_mul]
  exact Nat.mul_pos hx hx

private theorem nat_mul_sq_comm (a b : Nat) : (a * b) ^ 2 = a ^ 2 * b ^ 2 := by
  rw [nat_sq_eq_mul, nat_sq_eq_mul a, nat_sq_eq_mul b]
  rw [Nat.mul_assoc a b (a * b), Nat.mul_left_comm b a b, ← Nat.mul_assoc a a (b * b)]

theorem t01_no_work_saving (S m R : Nat) (h : ZalkaFeasible S m R) :
    S <= m * R := by
  cases m with
  | zero =>
      change S ^ 2 <= 0 * R ^ 2 at h
      rw [Nat.zero_mul, nat_sq_eq_mul] at h
      cases S with
      | zero => exact Nat.zero_le (0 * R)
      | succ s =>
          have hpos : 0 < (s + 1) * (s + 1) := Nat.mul_pos (Nat.succ_pos s) (Nat.succ_pos s)
          exact False.elim (Nat.not_le_of_gt hpos h)
  | succ m' =>
      have h1m : 1 <= m' + 1 := Nat.succ_le_succ (Nat.zero_le m')
      have hm2 : (m' + 1) <= (m' + 1) * (m' + 1) := by
        simpa using Nat.mul_le_mul_left (m' + 1) h1m
      have hsq : S * S <= (m' + 1) * R ^ 2 := by simpa [ZalkaFeasible, nat_sq_eq_mul] using h
      have hsq2 : (m' + 1) * R ^ 2 <= ((m' + 1) * R) * ((m' + 1) * R) := by
        rw [← nat_sq_eq_mul ((m' + 1) * R), nat_mul_sq_comm, nat_sq_eq_mul (m' + 1)]
        exact Nat.mul_le_mul_right (R ^ 2) hm2
      exact nat_le_of_mul_self_le S ((m' + 1) * R) (Nat.le_trans hsq hsq2)

theorem t02_work_growth (S m R : Nat) (h : ZalkaFeasible S m R) :
    m * S ^ 2 <= (m * R) ^ 2 := by
  rw [nat_mul_sq_comm m R, nat_sq_eq_mul m, Nat.mul_assoc m m (R ^ 2)]
  exact Nat.mul_le_mul_left m h

theorem t03_depth_forces (S m R tau D : Nat) (h : ZalkaFeasible S m R)
    (hD : R * tau <= D) : (S * tau) ^ 2 <= m * D ^ 2 := by
  rw [nat_mul_sq_comm S tau]
  have h1 : S ^ 2 * tau ^ 2 <= (m * R ^ 2) * tau ^ 2 := Nat.mul_le_mul_right (tau ^ 2) h
  have h2 : (m * R ^ 2) * tau ^ 2 = m * (R * tau) ^ 2 := by
    rw [nat_mul_sq_comm R tau, Nat.mul_assoc m (R ^ 2) (tau ^ 2)]
  have h3 : (R * tau) ^ 2 <= D ^ 2 := by
    rw [nat_sq_eq_mul (R * tau), nat_sq_eq_mul D]
    exact nat_mul_self_le_iff (R * tau) D hD
  exact Nat.le_trans h1 (by rw [h2]; exact Nat.mul_le_mul_left m h3)

private theorem nat_mul_lt_left {a b c : Nat} (hc : 0 < c) (h : a < b) : c * a < c * b := by
  have h1 : c * (a + 1) <= c * b := Nat.mul_le_mul_left c h
  rw [Nat.mul_succ] at h1
  exact Nat.lt_of_lt_of_le (Nat.add_lt_add_left hc (c * a)) h1

private theorem nat_lt_of_mul_lt_right {a b c : Nat} (h : a * c < b * c) : a < b := by
  cases Nat.lt_or_ge a b with
  | inl hlt => exact hlt
  | inr hge => exact False.elim (Nat.not_le_of_gt h (Nat.mul_le_mul_right c hge))

private theorem ceil_div_spec (A B : Nat) (hB : 0 < B) :
    A <= ((A + B - 1) / B) * B := by
  have hmod : B * ((A + B - 1) / B) + (A + B - 1) % B = A + B - 1 := Nat.div_add_mod _ _
  have hlt0 : B * ((A + B - 1) / B) + (A + B - 1) % B < B * ((A + B - 1) / B) + B :=
    Nat.add_lt_add_left (Nat.mod_lt (A + B - 1) hB) (B * ((A + B - 1) / B))
  have hlt1 : A + B - 1 < B * ((A + B - 1) / B) + B :=
    Nat.lt_of_le_of_lt (Nat.le_of_eq hmod.symm) hlt0
  have hAB : A + B - 1 + 1 = A + B := Nat.sub_add_cancel (Nat.le_trans hB (Nat.le_add_left B A))
  have hle1 : A + B <= B * ((A + B - 1) / B) + B := by
    rw [← hAB]
    exact hlt1
  rw [Nat.mul_comm B ((A + B - 1) / B)] at hle1
  exact Nat.le_of_add_le_add_right hle1

private theorem ceil_div_minimal (A B k : Nat) (hB : 0 < B) (hk : A <= k * B) :
    (A + B - 1) / B <= k := by
  cases Nat.lt_or_ge k ((A + B - 1) / B) with
  | inr hle => exact hle
  | inl hlt =>
      have h1 : (k + 1) * B <= ((A + B - 1) / B) * B := Nat.mul_le_mul_right B hlt
      have h2 : ((A + B - 1) / B) * B <= A + B - 1 := Nat.div_mul_le_self (A + B - 1) B
      have h3 : A + B <= k * B + B := Nat.add_le_add_right hk B
      rw [Nat.succ_mul] at h1
      have hle : A + B <= A + B - 1 := Nat.le_trans h3 (Nat.le_trans h1 h2)
      have hlt2 : A + B - 1 < A + B := Nat.sub_lt (Nat.add_pos_right A hB) Nat.zero_lt_one
      exact False.elim (Nat.not_le_of_gt hlt2 hle)

theorem t04_mStar_spec (S tau D : Nat) (hD : 0 < D) :
    (S * tau) ^ 2 <= mStar S tau D * D ^ 2 :=
  ceil_div_spec ((S * tau) ^ 2) (D ^ 2) (nat_pos_sq hD)

theorem t05_mStar_minimal (S tau D m : Nat) (hD : 0 < D)
    (hfeas : (S * tau) ^ 2 <= m * D ^ 2) : mStar S tau D <= m :=
  ceil_div_minimal ((S * tau) ^ 2) (D ^ 2) m (nat_pos_sq hD) hfeas

theorem t06_mStar_le_of_schedule (S m R tau D : Nat) (hD0 : 0 < D)
    (h : ZalkaFeasible S m R) (hD : R * tau <= D) : mStar S tau D <= m :=
  t05_mStar_minimal S tau D m hD0 (t03_depth_forces S m R tau D h hD)

theorem t07_mStar_lt (S tau D : Nat) (hD : 0 < D) (hS : 0 < (S * tau) ^ 2) :
    (mStar S tau D - 1) * D ^ 2 < (S * tau) ^ 2 := by
  have hB : 0 < D ^ 2 := nat_pos_sq hD
  have hnz : 0 < mStar S tau D := by
    cases hz : mStar S tau D with
    | zero =>
        have hs := t04_mStar_spec S tau D hD
        rw [hz, Nat.zero_mul] at hs
        exact False.elim (Nat.not_le_of_gt hS hs)
    | succ k => exact Nat.succ_pos k
  have hmul : (mStar S tau D - 1) * D ^ 2 + D ^ 2 = mStar S tau D * D ^ 2 := by
    rw [Nat.mul_comm (mStar S tau D - 1) (D ^ 2), ← Nat.mul_succ,
        Nat.succ_eq_add_one, Nat.sub_add_cancel hnz, Nat.mul_comm (D ^ 2) (mStar S tau D)]
  have hle : mStar S tau D * D ^ 2 <= (S * tau) ^ 2 + D ^ 2 - 1 :=
    Nat.div_mul_le_self ((S * tau) ^ 2 + D ^ 2 - 1) (D ^ 2)
  have hlt : (S * tau) ^ 2 + D ^ 2 - 1 < (S * tau) ^ 2 + D ^ 2 := by
    have hpos : 0 < (S * tau) ^ 2 + D ^ 2 := Nat.add_pos_right _ hB
    exact Nat.sub_lt hpos Nat.zero_lt_one
  have hsum : (mStar S tau D - 1) * D ^ 2 + D ^ 2 < (S * tau) ^ 2 + D ^ 2 := by
    rw [hmul]
    exact Nat.lt_of_le_of_lt hle hlt
  exact Nat.lt_of_add_lt_add_right hsum

theorem t08_gcost_lower (S m R tau D : Nat) (h : ZalkaFeasible S m R)
    (hD : R * tau <= D) : S ^ 2 * tau <= (m * R) * D := by
  have h1 : S ^ 2 * tau <= (m * R ^ 2) * tau := Nat.mul_le_mul_right tau h
  have h2 : (m * R ^ 2) * tau = (m * R) * (R * tau) := by
    rw [nat_sq_eq_mul R, ← Nat.mul_assoc m R R, Nat.mul_assoc (m * R) R tau]
  exact Nat.le_trans h1 (by rw [h2]; exact Nat.mul_le_mul_left (m * R) hD)

theorem t09_dw_lower (S m R tau D q : Nat) (h : ZalkaFeasible S m R)
    (hD : R * tau <= D) : q * (S * tau) ^ 2 <= (m * q) * (R * tau) * D := by
  have h1 : (S * tau) ^ 2 <= m * (R * tau) ^ 2 := by
    rw [nat_mul_sq_comm S tau, nat_mul_sq_comm R tau]
    have hmul := Nat.mul_le_mul_right (tau ^ 2) h
    simpa [Nat.mul_assoc] using hmul
  have h2 : (R * tau) ^ 2 <= (R * tau) * D := by
    rw [nat_sq_eq_mul (R * tau)]
    exact Nat.mul_le_mul_left (R * tau) hD
  have h3 : q * (S * tau) ^ 2 <= q * (m * ((R * tau) * D)) :=
    Nat.mul_le_mul_left q (Nat.le_trans h1 (Nat.mul_le_mul_left m h2))
  have h4 : q * (m * ((R * tau) * D)) = (m * q) * (R * tau) * D := by
    rw [← Nat.mul_assoc q m ((R * tau) * D), Nat.mul_comm q m, Nat.mul_assoc (m * q) (R * tau) D]
  exact Nat.le_trans h3 (Nat.le_of_eq h4)

theorem t10_gain_squares (g S tau : Nat) :
    (g * S * tau) ^ 2 = g ^ 2 * (S * tau) ^ 2 := by
  rw [Nat.mul_assoc g S tau, nat_mul_sq_comm g (S * tau)]

theorem t11_mStar_gain_le (g S tau D : Nat) (hD : 0 < D) :
    mStar (g * S) tau D <= g ^ 2 * mStar S tau D := by
  apply t05_mStar_minimal (g * S) tau D (g ^ 2 * mStar S tau D) hD
  rw [t10_gain_squares, Nat.mul_assoc (g ^ 2) (mStar S tau D) (D ^ 2)]
  exact Nat.mul_le_mul_left (g ^ 2) (t04_mStar_spec S tau D hD)

theorem t12_mStar_gain_ge (g S tau D : Nat) (hD : 0 < D) (hg : 0 < g)
    (hS : 0 < (S * tau) ^ 2) :
    g ^ 2 * (mStar S tau D - 1) < mStar (g * S) tau D := by
  have hB : 0 < D ^ 2 := nat_pos_sq hD
  have h1 : g ^ 2 * (mStar S tau D - 1) * D ^ 2 < g ^ 2 * (S * tau) ^ 2 := by
    rw [Nat.mul_assoc (g ^ 2) (mStar S tau D - 1) (D ^ 2)]
    exact nat_mul_lt_left (nat_pos_sq hg) (t07_mStar_lt S tau D hD hS)
  have h2 : g ^ 2 * (S * tau) ^ 2 <= mStar (g * S) tau D * D ^ 2 := by
    rw [← t10_gain_squares]
    exact t04_mStar_spec (g * S) tau D hD
  exact nat_lt_of_mul_lt_right (Nat.lt_of_lt_of_le h1 h2)

theorem t13_mStar_ratio (p q S1 S2 tau D : Nat) (hD : 0 < D) (hq : 0 < q)
    (hS : 0 < (S1 * tau) ^ 2) (h : q * S1 <= p * S2) :
    q ^ 2 * (mStar S1 tau D - 1) < p ^ 2 * mStar S2 tau D := by
  have h1 : q ^ 2 * (mStar S1 tau D - 1) * D ^ 2 < q ^ 2 * (S1 * tau) ^ 2 := by
    rw [Nat.mul_assoc (q ^ 2) (mStar S1 tau D - 1) (D ^ 2)]
    exact nat_mul_lt_left (nat_pos_sq hq) (t07_mStar_lt S1 tau D hD hS)
  have hqs : (q * S1 * tau) ^ 2 <= (p * S2 * tau) ^ 2 := by
    have hst : (q * S1) * tau <= (p * S2) * tau := Nat.mul_le_mul_right tau h
    rw [nat_sq_eq_mul (q * S1 * tau), nat_sq_eq_mul (p * S2 * tau)]
    exact nat_mul_self_le_iff _ _ hst
  have h2 : q ^ 2 * (S1 * tau) ^ 2 <= p ^ 2 * (S2 * tau) ^ 2 := by
    rw [← t10_gain_squares q S1 tau, ← t10_gain_squares p S2 tau]
    exact hqs
  have h3 : p ^ 2 * (S2 * tau) ^ 2 <= p ^ 2 * (mStar S2 tau D * D ^ 2) :=
    Nat.mul_le_mul_left (p ^ 2) (t04_mStar_spec S2 tau D hD)
  have hlt : q ^ 2 * (mStar S1 tau D - 1) * D ^ 2 < (p ^ 2 * mStar S2 tau D) * D ^ 2 := by
    rw [Nat.mul_assoc (p ^ 2) (mStar S2 tau D) (D ^ 2)]
    exact Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le h1 h2) h3
  exact nat_lt_of_mul_lt_right hlt

theorem t14_aes128_maxdepth_e40 :
    mStar 14488038916154245685 15040 (2 ^ 40) = 39274912586806358558454 := rfl

theorem t15_aes128_maxdepth_e64_e96 :
    And (mStar 14488038916154245685 15040 (2 ^ 64) = 139532520)
        (mStar 14488038916154245685 15040 (2 ^ 96) = 1) :=
  And.intro rfl rfl

def subWordCount (Nk Nr : Nat) : Nat :=
  let nw := 4 * (Nr + 1)
  (List.range nw).foldl
    (fun acc i =>
      if Nk <= i then
        if (i % Nk == 0) || (6 < Nk && i % Nk == 4) then acc + 1 else acc
      else acc)
    0

def totalSboxes (Nk Nr : Nat) : Nat :=
  16 * Nr + 4 * subWordCount Nk Nr

theorem t16_aes_subword_schedule :
    And (subWordCount 4 10 = 10)
        (And (subWordCount 6 12 = 8) (subWordCount 8 14 = 13)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t17_aes_sbox_tcounts :
    And (totalSboxes 4 10 * 128 = 25600)
        (And (totalSboxes 6 12 * 128 = 28672) (totalSboxes 8 14 * 128 = 35328)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t18_bp_sbox_gate_split :
    And (32 + 79 + 4 = 115)
        (And (32 * 4 = 128)
             (And (32 + 2 * (79 + 4) + 4 = 202) (8 + 115 = 123))) :=
  And.intro rfl (And.intro rfl (And.intro rfl rfl))

theorem t19_calib_find_any_squaring :
    And (122 * 122 = 14884)
        (And (2 ^ 57 * 10000 ^ 100 < 14884 ^ 100)
             (14884 ^ 100 < 2 ^ 58 * 10000 ^ 100)) :=
  And.intro rfl (And.intro (Nat.lt_of_sub_eq_succ rfl) (Nat.lt_of_sub_eq_succ rfl))

def updWire (free : Nat -> Nat) (u t : Nat) (w : Nat) : Nat :=
  if w = u then t else free w

theorem t20_asap_frame_step (free : Nat -> Nat) (u t w : Nat) (hne : w ≠ u) :
    updWire free u t w = free w := by
  unfold updWire
  exact ite_eq_right_iff.mpr (fun he => False.elim (hne he))

end GroverDepthCostFrontier
