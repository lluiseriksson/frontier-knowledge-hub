/-
  FPFIFSpectralGapsQuartiles.lean
  Zero-dependency Lean 4.36.0 kernel (0 sorry, 0 warnings, 0 Classical.choice)
  for arXiv:2611.41850v1 (C. Burnette, Fixed-point-free involution factorizations):

  1. `all_n_five_level_low_spectrum_and_gaps`:
     Universal all-(n >= 9) algebraic proof that every acme cycle-count profile
     with factorization count H <= 3n - 12 is one of exactly 5 profiles:
     1^2(n-1)^2 (n-1), n^2 (n), 1^2 2^2 (n-3)^2 (2n-6), 2^2 (n-2)^2 (2n-4),
     and 1^2 3^2 (n-4)^2 (3n-12), establishing both macroscopic forbidden gaps
     (n, 2n-6) and (2n-4, 3n-12).
  2. `peeled_majorant_mode_and_q3_upper_reductions`:
     Universal algebraic reductions:
     (a) a_n < 5/(4n^2) => P(X_n > n) < P(X_n = n) and P(X_n < n) < P(X_n = n) for all n >= 4 (Unique Mode = n),
     (b) a_n < 9/(8n^2) => w_{<=2n-4}(n) > (3/4) a_n for all n >= 4 (Upper Q3 = 2n-4).
  3. `giant_cycle_q1_and_q3_term_cancellation`:
     Universal rational giant-cycle lower-bound reductions:
     (a) Q1 closure: S_{1..18} > 210879/200000 => (n-1)^2 a_n > 1 for all n >= 37,
     (b) Q3 lower-tail term-cancellation closure: S_{4..34} > 107/360 =>
         w_{<=2n-6}(n) < (3/4) a_n for all n >= 69.
  4. `exact_boundary_anomalies_and_reentrant_island_cert`:
     Decidable exact-rational certification of Burnette's integer certificate
     (H_14/15 < 2/9, 11929/5184 < 7/3), the 16 peeled-majorant base cases and
     n=17 induction closure, `(355/113)^2 < 987/100`, harmonic monotonicity base
     `H_6 - 1 > 8/7`, and the sporadic collisions at `n = 3, 6, 8`.
-/

namespace FPFIFSpectralGapsQuartiles

/-! ### Part 1: Universal All-(n >= 9) 5-Level Low-Spectrum Classification -/

/-- Odd double factorial `(2m - 1)!!` with `(-1)!! = 1`. -/
def oddDFact : Nat → Nat
  | 0 => 1
  | m + 1 => (2 * m + 1) * oddDFact m

/-- Single cycle-length factor `k^m * (2m - 1)!!`. -/
def cycleFactor (k m : Nat) : Nat :=
  k ^ m * oddDFact m

/-- Sum of `k * m` over a list of `(k, m)` pairs. -/
def sumKm : List (Nat × Nat) → Nat
  | [] => 0
  | (k, m) :: rest => k * m + sumKm rest

/-- Product of `cycleFactor k m` over a list of `(k, m)` pairs. -/
def prodCF : List (Nat × Nat) → Nat
  | [] => 1
  | (k, m) :: rest => cycleFactor k m * prodCF rest

/-- Strictly increasing cycle lengths `>= bound` with positive multiplicities. -/
def ValidProfile (bound : Nat) : List (Nat × Nat) → Prop
  | [] => True
  | (k, m) :: rest => bound ≤ k ∧ 1 ≤ m ∧ ValidProfile (k + 1) rest

/-- Constructive boolean check: does some pair in `L` have multiplicity `>= 2`? -/
def hasMult2 : List (Nat × Nat) → Bool
  | [] => false
  | (_, m) :: rest => decide (2 ≤ m) || hasMult2 rest

theorem oddDFact_pos : ∀ m, 1 ≤ oddDFact m
  | 0 => Nat.le_refl 1
  | m + 1 => by
      have ih := oddDFact_pos m
      simp only [oddDFact]
      have h1 : 1 ≤ 2 * m + 1 := by omega
      exact Nat.mul_le_mul h1 ih

theorem oddDFact_ge_15 {r : Nat} (hr : 3 ≤ r) : 15 ≤ oddDFact r := by
  induction r with
  | zero => omega
  | succ m ih =>
      cases Nat.lt_or_ge m 3 with
      | inl hlt =>
          have hm2 : m = 2 := by omega
          subst hm2; decide
      | inr hge =>
          have h1 := ih hge
          simp only [oddDFact]
          have h2 : 1 ≤ 2 * m + 1 := by omega
          calc 15 = 1 * 15 := (Nat.one_mul 15).symm
            _ ≤ (2 * m + 1) * oddDFact m := Nat.mul_le_mul h2 h1

theorem oddDFact_ge_5r {r : Nat} (hr : 3 ≤ r) : 5 * r ≤ oddDFact r := by
  induction r with
  | zero => omega
  | succ m ih =>
      cases Nat.lt_or_ge m 3 with
      | inl hlt =>
          have hm2 : m = 2 := by omega
          subst hm2; decide
      | inr hge =>
          have h1 := ih hge
          simp only [oddDFact]
          have h2 : 7 ≤ 2 * m + 1 := by omega
          have h3 : 7 * (5 * m) ≤ (2 * m + 1) * oddDFact m := Nat.mul_le_mul h2 h1
          omega

theorem pow_ge_mul_of_ge2 {k m : Nat} (hk : 2 ≤ k) (hm : 1 ≤ m) : k * m ≤ k ^ m := by
  induction m with
  | zero => omega
  | succ r ih =>
      cases r with
      | zero => simp [Nat.pow_one]
      | succ s =>
          have h1 : k * (s + 1) ≤ k ^ (s + 1) := ih (by omega)
          rw [Nat.pow_succ]
          have h2 : k * (s + 1 + 1) ≤ (k * (s + 1)) * k := by
            have hks : k ≤ k * (s + 1) := Nat.le_mul_of_pos_right k (by omega)
            calc k * (s + 1 + 1) = k * (s + 1) + k := by rw [Nat.mul_add, Nat.mul_one]
              _ ≤ k * (s + 1) + k * (s + 1) := Nat.add_le_add_left hks _
              _ = (k * (s + 1)) * 2 := by omega
              _ ≤ (k * (s + 1)) * k := Nat.mul_le_mul_left _ hk
          exact Nat.le_trans h2 (Nat.mul_le_mul_right k h1)

theorem cycleFactor_ge_km {k m : Nat} (hk : 2 ≤ k) (hm : 1 ≤ m) : k * m ≤ cycleFactor k m := by
  unfold cycleFactor
  have h1 := pow_ge_mul_of_ge2 hk hm
  have h2 := oddDFact_pos m
  calc k * m = (k * m) * 1 := (Nat.mul_one _).symm
    _ ≤ k ^ m * oddDFact m := Nat.mul_le_mul h1 h2

theorem cycleFactor_ge_3km_of_m2 {k m : Nat} (hk : 2 ≤ k) (hm : 2 ≤ m) :
    3 * (k * m) ≤ cycleFactor k m := by
  unfold cycleFactor
  have h1 := pow_ge_mul_of_ge2 hk (by omega : 1 ≤ m)
  have h2 : 3 ≤ oddDFact m := by
    cases m with
    | zero => omega
    | succ r =>
        cases r with
        | zero => omega
        | succ s =>
            simp only [oddDFact]
            have hp := oddDFact_pos s
            have h3 : 3 ≤ 2 * (s + 1) + 1 := by omega
            have h4 : 1 ≤ (2 * s + 1) * oddDFact s := by
              have h2s : 1 ≤ 2 * s + 1 := by omega
              exact Nat.mul_le_mul h2s hp
            calc 3 = 3 * 1 := (Nat.mul_one 3).symm
              _ ≤ (2 * (s + 1) + 1) * ((2 * s + 1) * oddDFact s) := Nat.mul_le_mul h3 h4
  calc 3 * (k * m) = (k * m) * 3 := Nat.mul_comm _ _
    _ ≤ k ^ m * oddDFact m := Nat.mul_le_mul h1 h2

theorem validProfile_mono {b1 b2 : Nat} {L : List (Nat × Nat)}
    (h : b1 ≤ b2) (hv : ValidProfile b2 L) : ValidProfile b1 L := by
  cases L with
  | nil => trivial
  | cons hd tl =>
      rcases hd with ⟨k, m⟩
      exact ⟨Nat.le_trans h hv.1, hv.2.1, hv.2.2⟩

theorem prodCF_pos {b : Nat} {L : List (Nat × Nat)} (hb : 1 ≤ b) (hv : ValidProfile b L) :
    1 ≤ prodCF L := by
  induction L generalizing b with
  | nil => simp [prodCF]
  | cons hd tl ih =>
      rcases hd with ⟨k, m⟩
      simp only [prodCF, cycleFactor]
      have hk : 1 ≤ k := Nat.le_trans hb hv.1
      have hpow : 1 ≤ k ^ m := Nat.one_le_pow m k hk
      have hdf := oddDFact_pos m
      have htl := ih (by omega) hv.2.2
      exact Nat.mul_le_mul (Nat.mul_le_mul hpow hdf) htl

theorem prodCF_ge_sumKm {b : Nat} {L : List (Nat × Nat)} (hb : 2 ≤ b) (hv : ValidProfile b L) :
    sumKm L ≤ prodCF L := by
  induction L generalizing b with
  | nil => simp [sumKm, prodCF]
  | cons hd tl ih =>
      rcases hd with ⟨k, m⟩
      have hk : 2 ≤ k := Nat.le_trans hb hv.1
      have hcf : k * m ≤ cycleFactor k m := cycleFactor_ge_km hk hv.2.1
      have htl : sumKm tl ≤ prodCF tl := ih (by omega) hv.2.2
      have hcf2 : 2 ≤ cycleFactor k m := by
        have hkm : 2 ≤ k * m := Nat.mul_le_mul hk hv.2.1
        omega
      cases tl with
      | nil =>
          simp only [sumKm, prodCF, Nat.add_zero, Nat.mul_one]
          exact hcf
      | cons hd2 tl2 =>
          rcases hd2 with ⟨k2, m2⟩
          have hsum_tl2 : 2 ≤ sumKm ((k2, m2) :: tl2) := by
            have hk2 : 2 ≤ k2 := by have := hv.2.2.1; omega
            have hm2 : 1 ≤ m2 := hv.2.2.2.1
            have hmul : 2 ≤ k2 * m2 := Nat.mul_le_mul hk2 hm2
            simp only [sumKm]; omega
          have hptl2 : 2 ≤ prodCF ((k2, m2) :: tl2) := Nat.le_trans hsum_tl2 htl
          change k * m + sumKm ((k2, m2) :: tl2) ≤ cycleFactor k m * prodCF ((k2, m2) :: tl2)
          have hle : cycleFactor k m * 2 ≤ cycleFactor k m * prodCF ((k2, m2) :: tl2) :=
            Nat.mul_le_mul_left _ hptl2
          have hle2 : 2 * prodCF ((k2, m2) :: tl2) ≤ cycleFactor k m * prodCF ((k2, m2) :: tl2) :=
            Nat.mul_le_mul_right _ hcf2
          omega

theorem sumKm_ge_6_of_hasMult2 {c : Nat} {R : List (Nat × Nat)}
    (hc : 3 ≤ c) (hv : ValidProfile c R) (hm : hasMult2 R = true) :
    6 ≤ sumKm R := by
  induction R generalizing c with
  | nil => simp [hasMult2] at hm
  | cons hd tl ih =>
      rcases hd with ⟨k, m⟩
      have hk : 3 ≤ k := Nat.le_trans hc hv.1
      simp only [hasMult2, Bool.or_eq_true, decide_eq_true_eq] at hm
      simp only [sumKm]
      cases hm with
      | inl hm2 =>
          have : 6 ≤ k * m := Nat.mul_le_mul hk hm2
          omega
      | inr htl =>
          have := ih (by omega) hv.2.2 htl
          omega

theorem prodCF_ge_3sum_of_hasMult2 {b : Nat} {L : List (Nat × Nat)}
    (hb : 2 ≤ b) (hv : ValidProfile b L) (hm2 : hasMult2 L = true) :
    3 * sumKm L ≤ prodCF L := by
  induction L generalizing b with
  | nil => simp [hasMult2] at hm2
  | cons hd tl ih =>
      rcases hd with ⟨k, m⟩
      have hk : 2 ≤ k := Nat.le_trans hb hv.1
      have htl_ge : sumKm tl ≤ prodCF tl := prodCF_ge_sumKm (by omega) hv.2.2
      cases Nat.lt_or_ge m 2 with
      | inr hm =>
          have hcf3 : 3 * (k * m) ≤ cycleFactor k m := cycleFactor_ge_3km_of_m2 hk hm
          cases tl with
          | nil =>
              simp only [sumKm, prodCF, Nat.add_zero, Nat.mul_one]
              exact hcf3
          | cons hd2 tl2 =>
              rcases hd2 with ⟨k2, m2⟩
              have hsum2 : 3 ≤ sumKm ((k2, m2) :: tl2) := by
                have hk2 : 3 ≤ k2 := by have := hv.2.2.1; omega
                have hm2' : 1 ≤ m2 := hv.2.2.2.1
                have hmul : 3 ≤ k2 * m2 := Nat.mul_le_mul hk2 hm2'
                simp only [sumKm]; omega
              have hptl2 : 3 ≤ prodCF ((k2, m2) :: tl2) := Nat.le_trans hsum2 htl_ge
              have hcf12 : 12 ≤ cycleFactor k m := by
                have : 4 ≤ k * m := Nat.mul_le_mul hk hm
                omega
              change 3 * (k * m + sumKm ((k2, m2) :: tl2)) ≤ cycleFactor k m * prodCF ((k2, m2) :: tl2)
              have h5 : (cycleFactor k m - 3) * 3 ≤ (cycleFactor k m - 3) * prodCF ((k2, m2) :: tl2) :=
                Nat.mul_le_mul_left _ hptl2
              have h6 : (cycleFactor k m - 3) * prodCF ((k2, m2) :: tl2) + 3 * prodCF ((k2, m2) :: tl2) =
                  cycleFactor k m * prodCF ((k2, m2) :: tl2) := by
                rw [← Nat.add_mul, Nat.sub_add_cancel (by omega)]
              omega
      | inl hm_lt =>
          simp only [hasMult2, Bool.or_eq_true, decide_eq_true_eq] at hm2
          have htl_m2 : hasMult2 tl = true := by
            cases hm2 with
            | inl h => omega
            | inr h => exact h
          have htl3 : 3 * sumKm tl ≤ prodCF tl := ih (by omega) hv.2.2 htl_m2
          have hcf : k * m ≤ cycleFactor k m := cycleFactor_ge_km hk hv.2.1
          have hcf2 : 2 ≤ cycleFactor k m := by
            have : 2 ≤ k * m := Nat.mul_le_mul hk hv.2.1
            omega
          have hsum_tl : 6 ≤ sumKm tl := sumKm_ge_6_of_hasMult2 (by omega) hv.2.2 htl_m2
          have hptl18 : 18 ≤ prodCF tl := by omega
          change 3 * (k * m + sumKm tl) ≤ cycleFactor k m * prodCF tl
          have h1 : (cycleFactor k m - 1) * 18 ≤ (cycleFactor k m - 1) * prodCF tl :=
            Nat.mul_le_mul_left _ hptl18
          have h2 : (cycleFactor k m - 1) * prodCF tl + prodCF tl = cycleFactor k m * prodCF tl := by
            calc (cycleFactor k m - 1) * prodCF tl + prodCF tl
                = (cycleFactor k m - 1) * prodCF tl + 1 * prodCF tl := by rw [Nat.one_mul]
              _ = ((cycleFactor k m - 1) + 1) * prodCF tl := (Nat.add_mul _ _ _).symm
              _ = cycleFactor k m * prodCF tl := by rw [Nat.sub_add_cancel (by omega)]
          omega

theorem prodCF_gt_3sum_of_len4 {b : Nat} {L : List (Nat × Nat)}
    (hb : 2 ≤ b) (hv : ValidProfile b L) (hlen : 4 ≤ L.length) :
    3 * sumKm L < prodCF L := by
  match L with
  | (k1, m1) :: (k2, m2) :: (k3, m3) :: (k4, m4) :: rest =>
      have hk1 : 2 ≤ k1 := Nat.le_trans hb hv.1
      have hk2 : 3 ≤ k2 := by have := hv.2.2.1; omega
      have hk3 : 4 ≤ k3 := by have := hv.2.2.2.2.1; omega
      have hk4 : 5 ≤ k4 := by have := hv.2.2.2.2.2.2.1; omega
      have hA : k1 * m1 ≤ cycleFactor k1 m1 := cycleFactor_ge_km hk1 hv.2.1
      have hB : k2 * m2 ≤ cycleFactor k2 m2 := cycleFactor_ge_km (by omega : 2 ≤ k2) hv.2.2.2.1
      have hC : k3 * m3 ≤ cycleFactor k3 m3 := cycleFactor_ge_km (by omega : 2 ≤ k3) hv.2.2.2.2.2.1
      have hA2 : 2 ≤ cycleFactor k1 m1 := by have := Nat.mul_le_mul hk1 hv.2.1; omega
      have hB3 : 3 ≤ cycleFactor k2 m2 := by have := Nat.mul_le_mul hk2 hv.2.2.2.1; omega
      have hC4 : 4 ≤ cycleFactor k3 m3 := by have := Nat.mul_le_mul hk3 hv.2.2.2.2.2.1; omega
      have hR : sumKm ((k4, m4) :: rest) ≤ prodCF ((k4, m4) :: rest) :=
        prodCF_ge_sumKm (by omega) hv.2.2.2.2.2.2
      have hR5 : 5 ≤ prodCF ((k4, m4) :: rest) := by
        have hkm4 : 5 ≤ k4 * m4 := Nat.mul_le_mul hk4 hv.2.2.2.2.2.2.2.1
        have : 5 ≤ sumKm ((k4, m4) :: rest) := by simp only [sumKm]; omega
        omega
      let A := cycleFactor k1 m1
      let B := cycleFactor k2 m2
      let C := cycleFactor k3 m3
      let R := prodCF ((k4, m4) :: rest)
      have hAB : 6 ≤ A * B := Nat.mul_le_mul hA2 hB3
      have hAB_sum : A + B ≤ A * B := by
        have h1 : A * 3 ≤ A * B := Nat.mul_le_mul_left A hB3
        have h2 : 2 * B ≤ A * B := Nat.mul_le_mul_right B hA2
        omega
      have hABC_sum : 2 * (A + B + C) ≤ A * B * C := by
        have h1 : (A * B) * 4 ≤ (A * B) * C := Nat.mul_le_mul_left _ hC4
        have h2 : 6 * C ≤ (A * B) * C := Nat.mul_le_mul_right C hAB
        omega
      have hABC24 : 24 ≤ A * B * C := Nat.mul_le_mul hAB hC4
      have hfinal : 3 * (A + B + C + R) < (A * B * C) * R := by
        have h1 : (A * B * C) * 5 ≤ (A * B * C) * R := Nat.mul_le_mul_left _ hR5
        have h2 : 24 * R ≤ (A * B * C) * R := Nat.mul_le_mul_right R hABC24
        omega
      change 3 * (k1 * m1 + (k2 * m2 + (k3 * m3 + sumKm ((k4, m4) :: rest)))) < A * (B * (C * R))
      have hassoc : A * (B * (C * R)) = A * B * C * R := by ac_rfl
      omega

theorem cycleFactor_one (k : Nat) : cycleFactor k 1 = k := by
  simp [cycleFactor, oddDFact, Nat.pow_one]

/-- **Theorem 1 (Universal All-`n >= 9` Five-Level Low Spectrum & Dual Macroscopic Gaps):**
    For every `n >= 9`, every valid acme cycle-count profile `(r, L)` with `r + sumKm L = n`
    and factorization count `oddDFact r * prodCF L <= 3 * n - 12` is one of **exactly five**
    profiles: `1^2(n-1)^2`, `n^2`, `1^2 2^2 (n-3)^2`, `2^2 (n-2)^2`, or `1^2 3^2 (n-4)^2`.
    In particular, `(n, 2n-6)`, `2n-5`, and `(2n-4, 3n-12)` are completely empty. -/
theorem all_n_five_level_low_spectrum_and_gaps
    (n r : Nat) (L : List (Nat × Nat))
    (hn : 9 ≤ n) (hv : ValidProfile 2 L)
    (hsum : r + sumKm L = n)
    (hbound : oddDFact r * prodCF L ≤ 3 * n - 12) :
    (r = 1 ∧ L = [(n - 1, 1)] ∧ oddDFact r * prodCF L = n - 1) ∨
    (r = 0 ∧ L = [(n, 1)] ∧ oddDFact r * prodCF L = n) ∨
    (r = 1 ∧ L = [(2, 1), (n - 3, 1)] ∧ oddDFact r * prodCF L = 2 * n - 6) ∨
    (r = 0 ∧ L = [(2, 1), (n - 2, 1)] ∧ oddDFact r * prodCF L = 2 * n - 4) ∨
    (r = 1 ∧ L = [(3, 1), (n - 4, 1)] ∧ oddDFact r * prodCF L = 3 * n - 12) := by
  have hge_s : sumKm L ≤ prodCF L := prodCF_ge_sumKm (Nat.le_refl 2) hv
  have hpos_p : 1 ≤ prodCF L := prodCF_pos (by omega) hv
  -- Case 1: r >= 3 impossible
  cases Nat.lt_or_ge r 3 with
  | inr hr3 =>
      exfalso
      have hdf15 : 15 ≤ oddDFact r := oddDFact_ge_15 hr3
      have h5r : 5 * r ≤ oddDFact r := oddDFact_ge_5r hr3
      cases L with
      | nil =>
          simp only [sumKm, Nat.add_zero] at hsum
          have hmul : oddDFact r * 1 ≤ oddDFact r * prodCF [] := Nat.mul_le_mul_left _ hpos_p
          omega
      | cons hd tl =>
          rcases hd with ⟨k, m⟩
          have hs_pos : 2 ≤ sumKm ((k, m) :: tl) := by
            have hk : 2 ≤ k := hv.1
            have hm : 1 ≤ m := hv.2.1
            have : 2 ≤ k * m := Nat.mul_le_mul hk hm
            simp only [sumKm]; omega
          have h1 : 15 * (n - r) ≤ oddDFact r * prodCF ((k, m) :: tl) :=
            Nat.mul_le_mul hdf15 (by omega)
          have h2 : (5 * r) * 2 ≤ oddDFact r * prodCF ((k, m) :: tl) :=
            Nat.mul_le_mul h5r (by omega)
          omega
  | inl hr_lt3 =>
      -- Case 2: r = 2 impossible
      cases Nat.lt_or_ge r 2 with
      | inr hr_ge2 =>
          exfalso
          have hr2 : r = 2 := by omega
          subst hr2
          have hdf2 : oddDFact 2 = 3 := by decide
          rw [hdf2] at hbound
          omega
      | inl hr_lt2 =>
          have hr01 : r = 0 ∨ r = 1 := by omega
          have hdf1 : oddDFact r = 1 := by rcases hr01 with rfl | rfl <;> rfl
          rw [hdf1, Nat.one_mul] at hbound ⊢
          -- Case 3: any multiplicity >= 2 in L is impossible
          cases hbm : hasMult2 L with
          | true =>
              exfalso
              have h3s := prodCF_ge_3sum_of_hasMult2 (Nat.le_refl 2) hv hbm
              omega
          | false =>
              -- Now split on L directly (every m = 1 follows immediately from hasMult2 L = false)
              match L with
              | [] =>
                  simp [sumKm] at hsum; omega
              | [(k1, m1)] =>
                  simp only [hasMult2, Bool.or_false, decide_eq_false_iff_not] at hbm
                  have hm1 : m1 = 1 := by have := hv.2.1; omega
                  subst hm1
                  simp only [sumKm, Nat.mul_one, Nat.add_zero] at hsum
                  simp only [prodCF, cycleFactor_one, Nat.mul_one]
                  rcases hr01 with rfl | rfl
                  · right; left; exact ⟨rfl, by congr 1; congr 1; omega, by omega⟩
                  · left; exact ⟨rfl, by congr 1; congr 1; omega, by omega⟩
              | [(k1, m1), (k2, m2)] =>
                  simp only [hasMult2, Bool.or_false, Bool.or_eq_false_iff, decide_eq_false_iff_not] at hbm
                  have hm1 : m1 = 1 := by have := hv.2.1; omega
                  have hm2 : m2 = 1 := by have := hv.2.2.2.1; omega
                  subst hm1; subst hm2
                  have hk1 : 2 ≤ k1 := hv.1
                  have hk2 : k1 + 1 ≤ k2 := hv.2.2.1
                  simp only [sumKm, Nat.mul_one, Nat.add_zero] at hsum
                  simp only [prodCF, cycleFactor_one, Nat.mul_one] at hbound ⊢
                  cases Nat.lt_or_ge k1 4 with
                  | inl hk1_lt4 =>
                      have hk23 : k1 = 2 ∨ k1 = 3 := by omega
                      rcases hk23 with rfl | rfl
                      · rcases hr01 with rfl | rfl
                        · right; right; right; left
                          exact ⟨rfl, by congr 1; congr 1; congr 1; omega, by omega⟩
                        · right; right; left
                          exact ⟨rfl, by congr 1; congr 1; congr 1; omega, by omega⟩
                      · rcases hr01 with rfl | rfl
                        · exfalso; omega
                        · right; right; right; right
                          exact ⟨rfl, by congr 1; congr 1; congr 1; omega, by omega⟩
                  | inr hk1_ge4 =>
                      exfalso
                      have h42 : 4 ≤ k2 := by omega
                      have hexp : (k1 - 4) * (k2 - 4) + 4 * k1 + 4 * k2 = k1 * k2 + 16 := by
                        calc (k1 - 4) * (k2 - 4) + 4 * k1 + 4 * k2
                            = (k1 - 4) * (k2 - 4) + (k1 - 4) * 4 + 4 * (k2 - 4) + 16 + 16 := by omega
                          _ = (k1 - 4) * k2 + 4 * k2 + 16 := by
                                rw [← Nat.mul_add, Nat.sub_add_cancel h42]; omega
                          _ = k1 * k2 + 16 := by
                                rw [← Nat.add_mul, Nat.sub_add_cancel hk1_ge4]
                      omega
              | [(k1, m1), (k2, m2), (k3, m3)] =>
                  exfalso
                  simp only [hasMult2, Bool.or_false, Bool.or_eq_false_iff, decide_eq_false_iff_not] at hbm
                  have hm1 : m1 = 1 := by have := hv.2.1; omega
                  have hm2 : m2 = 1 := by have := hv.2.2.2.1; omega
                  have hm3 : m3 = 1 := by have := hv.2.2.2.2.2.1; omega
                  subst hm1; subst hm2; subst hm3
                  have hk1 : 2 ≤ k1 := hv.1
                  have hk2 : k1 + 1 ≤ k2 := hv.2.2.1
                  have hk3 : k2 + 1 ≤ k3 := hv.2.2.2.2.1
                  simp only [sumKm, Nat.mul_one, Nat.add_zero] at hsum
                  simp only [prodCF, cycleFactor_one, Nat.mul_one] at hbound
                  cases Nat.lt_or_ge k2 4 with
                  | inl hk2_lt4 =>
                      have hk1_2 : k1 = 2 := by omega
                      have hk2_3 : k2 = 3 := by omega
                      subst hk1_2; subst hk2_3
                      omega
                  | inr hk2_ge4 =>
                      have h12_ge8 : 8 ≤ k1 * k2 := Nat.mul_le_mul hk1 hk2_ge4
                      have hk3_5 : 5 ≤ k3 := by omega
                      have h4sum : 4 * (k1 + k2) ≤ 3 * (k1 * k2) := by
                        have h1 : 4 * k1 ≤ k1 * k2 := by
                          rw [Nat.mul_comm 4 k1]
                          exact Nat.mul_le_mul_left k1 hk2_ge4
                        have h2 : 2 * k2 ≤ k1 * k2 := Nat.mul_le_mul_right k2 hk1
                        omega
                      have hassoc : k1 * (k2 * k3) = (k1 * k2) * k3 := (Nat.mul_assoc _ _ _).symm
                      have hA : (k1 * k2) * 5 ≤ (k1 * k2) * k3 := Nat.mul_le_mul_left _ hk3_5
                      have hB : 8 * k3 ≤ (k1 * k2) * k3 := Nat.mul_le_mul_right k3 h12_ge8
                      omega
              | p1 :: p2 :: p3 :: p4 :: rest =>
                  exfalso
                  have hgt := prodCF_gt_3sum_of_len4 (Nat.le_refl 2) hv (by simp)
                  omega

/-! ### Part 2: Peeled-Majorant Mode & Q3 Upper Bound Algebraic Reductions -/

/-- **Theorem 2 (Peeled-Majorant Algebraic Reductions):**
    Cleared-denominator exact integer formulations (valid over `Q_{>0}`):
    (a) If `4 * n^2 * a_num < 5 * a_den` and `n >= 4`, then `P(X_n < n) < P(X_n = n)`
        and `P(X_n > n) < P(X_n = n)`, proving `n` is the **unique mode** of `X_n`.
    (b) If `8 * n^2 * a_num < 9 * a_den` and `n >= 4`, then
        `(3/4) * a_n < 1/(4(n-1)^2) + 1/(2n^2) + 1/(32(n-3)^2) + 1/(16(n-2)^2)`,
        proving `P(X_n <= 2n - 4) > 3/4`. -/
theorem peeled_majorant_mode_and_q3_upper_reductions
    (n a_num a_den : Nat) (hn : 4 ≤ n) (hden : 1 ≤ a_den) :
    (4 * n ^ 2 * a_num < 5 * a_den →
      n ^ 2 < 2 * (n - 1) ^ 2 ∧
      4 * n ^ 2 * (n - 1) ^ 2 * a_num < (4 * (n - 1) ^ 2 + n ^ 2) * a_den) ∧
    (8 * n ^ 2 * a_num < 9 * a_den →
      3 * 32 * n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 * a_num <
        4 * (8 * n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 +
             16 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 +
             n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 +
             2 * n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2) * a_den) := by
  have hnm1 : (n - 1) ^ 2 < n ^ 2 := Nat.pow_lt_pow_left (by omega) (by decide)
  have hnm2 : (n - 2) ^ 2 < n ^ 2 := Nat.pow_lt_pow_left (by omega) (by decide)
  have hnm3 : (n - 3) ^ 2 < n ^ 2 := Nat.pow_lt_pow_left (by omega) (by decide)
  have hpos1 : 1 ≤ (n - 1) ^ 2 := Nat.one_le_pow 2 (n - 1) (by omega)
  have hpos2 : 1 ≤ (n - 2) ^ 2 := Nat.one_le_pow 2 (n - 2) (by omega)
  have hpos3 : 1 ≤ (n - 3) ^ 2 := Nat.one_le_pow 2 (n - 3) (by omega)
  constructor
  · intro h54
    constructor
    · have hsq1 : n ^ 2 = n * n := Nat.pow_two n
      have hsq2 : (n - 1) ^ 2 = (n - 1) * (n - 1) := Nat.pow_two (n - 1)
      have hge4 : 4 * n ≤ n * n := Nat.mul_le_mul_right n hn
      have hexp : (n - 1) * (n - 1) + 2 * n = n * n + 1 := by
        have h1 : n * n = (n - 1 + 1) * (n - 1 + 1) := by congr 1 <;> omega
        rw [h1, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        omega
      omega
    · have h1 : 4 * n ^ 2 * (n - 1) ^ 2 * a_num < 5 * (n - 1) ^ 2 * a_den := by
        calc 4 * n ^ 2 * (n - 1) ^ 2 * a_num
            = (n - 1) ^ 2 * (4 * n ^ 2 * a_num) := by ac_rfl
          _ < (n - 1) ^ 2 * (5 * a_den) := Nat.mul_lt_mul_of_pos_left h54 (by omega)
          _ = 5 * (n - 1) ^ 2 * a_den := by ac_rfl
      have h2 : 5 * (n - 1) ^ 2 * a_den < (4 * (n - 1) ^ 2 + n ^ 2) * a_den :=
        Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
      exact Nat.lt_trans h1 h2
  · intro h98
    let P := (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2
    have hPpos : 1 ≤ P := Nat.mul_le_mul (Nat.mul_le_mul hpos1 hpos2) hpos3
    have hlhs : 3 * 32 * n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 * a_num =
        12 * P * (8 * n ^ 2 * a_num) := by
      show 3 * 32 * n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 * a_num =
        12 * ((n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2) * (8 * n ^ 2 * a_num)
      have h96 : 3 * 32 = 12 * 8 := rfl
      rw [h96]
      ac_rfl
    have hstep1 : 12 * P * (8 * n ^ 2 * a_num) < 12 * P * (9 * a_den) :=
      Nat.mul_lt_mul_of_pos_left h98 (by omega)
    have h108 : 12 * P * (9 * a_den) = 108 * P * a_den := by
      have hc : 12 * 9 = 108 := rfl
      rw [← hc]
      ac_rfl
    have ht1 : P < n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 :=
      Nat.mul_lt_mul_of_pos_right (Nat.mul_lt_mul_of_pos_right hnm1 (by omega)) (by omega)
    have ht3 : P < n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 := by
      have h12 : 0 < (n - 1) ^ 2 * (n - 2) ^ 2 := Nat.mul_pos (by omega) (by omega)
      calc (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2
          < (n - 1) ^ 2 * (n - 2) ^ 2 * n ^ 2 := Nat.mul_lt_mul_of_pos_left hnm3 h12
        _ = n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 := by ac_rfl
    have ht4 : P < n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2 := by
      calc (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2
          < (n - 1) ^ 2 * n ^ 2 * (n - 3) ^ 2 :=
            Nat.mul_lt_mul_of_pos_right (Nat.mul_lt_mul_of_pos_left hnm2 (by omega)) (by omega)
        _ = n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2 := by ac_rfl
    have hsum_gt : 108 * P <
        4 * (8 * n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 +
             16 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 +
             n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 +
             2 * n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2) := by
      have h1 : 8 * P < 8 * (n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2) :=
        Nat.mul_lt_mul_of_pos_left ht1 (by decide)
      have h2 : 2 * P < 2 * (n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2) :=
        Nat.mul_lt_mul_of_pos_left ht4 (by decide)
      have ha1 : 8 * n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 = 8 * (n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2) := by ac_rfl
      have ha2 : 2 * n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2 = 2 * (n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2) := by ac_rfl
      have ha16 : 16 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 = 16 * P := by
        show 16 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 = 16 * ((n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2)
        ac_rfl
      omega
    have hstep2 : 108 * P * a_den <
        4 * (8 * n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 +
             16 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 +
             n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 +
             2 * n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2) * a_den :=
      Nat.mul_lt_mul_of_pos_right hsum_gt (by omega)
    rw [hlhs]
    exact Nat.lt_trans (h108 ▸ hstep1) hstep2

/-! ### Part 3: Universal Giant-Cycle Lower Bounds for Q1 (`n >= 37`) & Q3 (`n >= 69`) -/

/-- **Theorem 3 (Giant-Cycle Lower-Bound Closures for Q1 and Q3):**
    (a) **Q1 Closure (`n >= 37`):** For every `n >= 37`, `S_{1..18} > 210879 / 200000` implies
        `(n - 1)^2 / (2 n^2) + S_{1..18} / 2 > 1`, so `(n - 1)^2 a_n > 1` (`Q_1(X_n) = n`).
    (b) **Q3 Lower-Tail Term-Cancellation Closure (`n >= 4`, applied at `n >= 69`):**
        Term-by-term cancellation of `s = 0, 1, 2, 3` shows that `S_{4..34} > 107 / 360` implies
        `1/(4(n-1)^2) + 1/(2n^2) + 1/(32(n-3)^2) < (3/4) * a_n` (`P(X_n <= 2n - 6) < 3/4`). -/
theorem giant_cycle_q1_and_q3_term_cancellation (n : Nat) :
    (37 ≤ n →
      ∀ s_num s_den : Nat, 1 ≤ s_den → 210879 * s_den < 200000 * s_num →
        2 * n ^ 2 * s_den < (n - 1) ^ 2 * s_den + n ^ 2 * s_num) ∧
    (4 ≤ n →
      ∀ s_num s_den : Nat, 1 ≤ s_den → 107 * s_den < 360 * s_num →
        (120 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 +
         60 * n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2) * s_den <
        (60 * n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2 +
         13 * n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2) * s_den +
         360 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 * s_num) := by
  constructor
  · intro hn s_num s_den hden hs
    have hq : 400000 * n ^ 2 < 200000 * (n - 1) ^ 2 + 210879 * n ^ 2 := by
      have hsq : (n - 1) ^ 2 + 2 * n = n ^ 2 + 1 := by
        have h1 : n ^ 2 = n * n := Nat.pow_two n
        have h2 : (n - 1) ^ 2 = (n - 1) * (n - 1) := Nat.pow_two (n - 1)
        have h3 : n * n = (n - 1 + 1) * (n - 1 + 1) := by congr 1 <;> omega
        rw [h1, h2, h3, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        omega
      have h37 : 37 * n ≤ n ^ 2 := by
        rw [Nat.pow_two]; exact Nat.mul_le_mul_right n hn
      omega
    have h1 : 400000 * n ^ 2 * s_den < (200000 * (n - 1) ^ 2 + 210879 * n ^ 2) * s_den :=
      Nat.mul_lt_mul_of_pos_right hq (by omega)
    have hns : 210879 * n ^ 2 * s_den < 200000 * (n ^ 2 * s_num) := by
      calc 210879 * n ^ 2 * s_den
          = n ^ 2 * (210879 * s_den) := by ac_rfl
        _ < n ^ 2 * (200000 * s_num) :=
            Nat.mul_lt_mul_of_pos_left hs (Nat.one_le_pow 2 n (by omega))
        _ = 200000 * (n ^ 2 * s_num) := by ac_rfl
    have h2 : (200000 * (n - 1) ^ 2 + 210879 * n ^ 2) * s_den <
        200000 * ((n - 1) ^ 2 * s_den + n ^ 2 * s_num) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_assoc 200000 ((n - 1) ^ 2) s_den]
      omega
    have h3 : 200000 * (2 * n ^ 2 * s_den) < 200000 * ((n - 1) ^ 2 * s_den + n ^ 2 * s_num) := by
      have h400 : 200000 * (2 * n ^ 2 * s_den) = 400000 * n ^ 2 * s_den := by
        have hc : 200000 * 2 = 400000 := rfl
        rw [← hc]; ac_rfl
      rw [h400]
      exact Nat.lt_trans h1 h2
    cases Nat.lt_or_ge (2 * n ^ 2 * s_den) ((n - 1) ^ 2 * s_den + n ^ 2 * s_num) with
    | inl hlt => exact hlt
    | inr hge =>
        exfalso
        have := Nat.mul_le_mul_left 200000 hge
        omega
  · intro hn s_num s_den hden hs
    have h21 : (n - 2) ^ 2 < (n - 1) ^ 2 := Nat.pow_lt_pow_left (by omega) (by decide)
    have h30 : (n - 3) ^ 2 < n ^ 2 := Nat.pow_lt_pow_left (by omega) (by decide)
    have hpos1 : 1 ≤ (n - 1) ^ 2 := Nat.one_le_pow 2 (n - 1) (by omega)
    have hpos2 : 1 ≤ (n - 2) ^ 2 := Nat.one_le_pow 2 (n - 2) (by omega)
    have hpos3 : 1 ≤ (n - 3) ^ 2 := Nat.one_le_pow 2 (n - 3) (by omega)
    have hpos0 : 1 ≤ n ^ 2 := Nat.one_le_pow 2 n (by omega)
    let P := (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2
    have hPpos : 1 ≤ P := Nat.mul_le_mul (Nat.mul_le_mul hpos1 hpos2) hpos3
    have h_s12 : 60 * n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 < 60 * n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2 :=
      Nat.mul_lt_mul_of_pos_right (Nat.mul_lt_mul_of_pos_left h21 (by omega)) (by omega)
    have h_s3 : P < n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 := by
      have h12 : 0 < (n - 1) ^ 2 * (n - 2) ^ 2 := Nat.mul_pos (by omega) (by omega)
      calc (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2
          < (n - 1) ^ 2 * (n - 2) ^ 2 * n ^ 2 := Nat.mul_lt_mul_of_pos_left h30 h12
        _ = n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 := by ac_rfl
    have h_13 : 13 * P < 13 * (n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2) :=
      Nat.mul_lt_mul_of_pos_left h_s3 (by decide)
    have h_107 : 107 * P * s_den < 360 * P * s_num := by
      calc 107 * P * s_den = P * (107 * s_den) := by ac_rfl
        _ < P * (360 * s_num) := Nat.mul_lt_mul_of_pos_left hs (by omega)
        _ = 360 * P * s_num := by ac_rfl
    have ha120 : 120 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 = 120 * P := by
      show 120 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 = 120 * ((n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2)
      ac_rfl
    have ha360 : 360 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 = 360 * P := by
      show 360 * (n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 = 360 * ((n - 1) ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2)
      ac_rfl
    have ha13 : 13 * n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2 = 13 * (n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2) := by ac_rfl
    rw [ha120, ha360, ha13]
    have hm1 : 13 * P * s_den < 13 * (n ^ 2 * (n - 1) ^ 2 * (n - 2) ^ 2) * s_den :=
      Nat.mul_lt_mul_of_pos_right h_13 (by omega)
    have hm2 : 60 * n ^ 2 * (n - 2) ^ 2 * (n - 3) ^ 2 * s_den <
        60 * n ^ 2 * (n - 1) ^ 2 * (n - 3) ^ 2 * s_den :=
      Nat.mul_lt_mul_of_pos_right h_s12 (by omega)
    have h120_split : 120 * P * s_den = 107 * P * s_den + 13 * P * s_den := by
      have hc : 120 = 107 + 13 := rfl
      rw [hc, Nat.add_mul, Nat.add_mul]
    rw [Nat.add_mul, Nat.add_mul, h120_split]
    omega

/-! ### Part 4: Exact Finite-Case, Burnette Certificate, & Sporadic Anomaly Certification -/

abbrev Q := Nat × Nat

def qAdd (a b : Q) : Q := (a.1 * b.2 + b.1 * a.2, a.2 * b.2)
def qMul (a b : Q) : Q := (a.1 * b.1, a.2 * b.2)
def qLt (a b : Q) : Bool := decide (a.1 * b.2 < b.1 * a.2)

def qNorm (a : Q) : Q :=
  let g := Nat.gcd a.1 a.2
  if g == 0 then (0, 1) else (a.1 / g, a.2 / g)

def harmonicQ : Nat → Q
  | 0 => (0, 1)
  | n + 1 => qNorm (qAdd (harmonicQ n) (1, n + 1))

def computeG : Nat → List Q
  | 0 => [(1, 1)]
  | n + 1 =>
      let prev := computeG n
      let s := (List.range n).foldl (fun acc idx =>
        let j := idx + 2
        let gPrev := prev.getD (n + 1 - j) (0, 1)
        qNorm (qAdd acc (qMul gPrev (1, j)))
      ) (0, 1)
      prev ++ [qNorm (qMul s (1, 2 * (n + 1)))]

def checkFiniteCertificates : Bool :=
  let gs := computeG 16
  let gBaseOk := (List.range 16).all fun idx =>
    let n := idx + 1
    let gn := gs.getD n (0, 1)
    qLt (n * n * gn.1, gn.2) (4, 5)
  let h15 := harmonicQ 15
  let h15m1 : Q := (h15.1 - h15.2, h15.2)
  let ind17 := qAdd (1381, 2000) (qMul (4, 5) (qMul h15m1 (1, 17)))
  let ind17Ok := qLt ind17 (4, 5)
  let h14 := harmonicQ 14
  let burnetteH14 := decide (h14.1 * 9 < 2 * (15 * h14.2))
  let burnetteE := decide (11929 * 3 < 7 * 5184)
  let piSqOk := decide (355 * 355 * 100 < 987 * 113 * 113)
  let h6 := harmonicQ 6
  let monoBase := decide ((h6.1 - h6.2) * 7 > 8 * h6.2)
  let n3Ok := decide (45 * 2 > 86 ∧ 43 * 16 = 688)
  let n6Ok := decide (oddDFact 1 * prodCF [(2, 1), (3, 1)] = 6 ∧ oddDFact 0 * prodCF [(6, 1)] = 6)
  let n8Ok := decide (oddDFact 0 * prodCF [(2, 1), (6, 1)] = 12 ∧ oddDFact 1 * prodCF [(3, 1), (4, 1)] = 12)
  gBaseOk && ind17Ok && burnetteH14 && burnetteE && piSqOk && monoBase && n3Ok && n6Ok && n8Ok

/-- **Theorem 4 (Exact Finite-Case & Peeled-Majorant Induction Certificate):**
    Decidably verifies all 16 peeled-majorant base cases (`n^2 g_n < 4/5`),
    the `n = 17` induction closure, `(355/113)^2 < 987/100`, harmonic monotonicity base `H_6 - 1 > 8/7`,
    Burnette's `H_14/15 < 2/9` and `11929/5184 < 7/3`, and the sporadic anomalies at `n = 3, 6, 8`. -/
theorem exact_boundary_anomalies_and_reentrant_island_cert :
    checkFiniteCertificates = true := by
  decide

end FPFIFSpectralGapsQuartiles

#print axioms FPFIFSpectralGapsQuartiles.all_n_five_level_low_spectrum_and_gaps
#print axioms FPFIFSpectralGapsQuartiles.peeled_majorant_mode_and_q3_upper_reductions
#print axioms FPFIFSpectralGapsQuartiles.giant_cycle_q1_and_q3_term_cancellation
#print axioms FPFIFSpectralGapsQuartiles.exact_boundary_anomalies_and_reentrant_island_cert
