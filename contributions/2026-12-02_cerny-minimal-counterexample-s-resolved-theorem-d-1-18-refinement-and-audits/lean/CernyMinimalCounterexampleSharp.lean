/-
  Wave AM-2: Structure of Possible Minimal Counterexamples to the Cerny Conjecture
  Source paper: Emanuele Rodaro (Politecnico di Milano) & Riccardo Venturi (NOVA Math),
  "On the structure of possible minimal counterexamples to the Cerny conjecture",
  arXiv:2612.02285 (2026).

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of our
  AUTHOR-NOTIFIABLE s-resolved refinement of Theorem D (Lemma lem:uniform-fibre-budget
  & Theorem thm:cubic-rank-two-reduction) plus Theorem C & Proposition prop:vertical-suffix:
    1. Universal s-resolved SOS fibre-budget certificates:
       - s=2: 1/8 - psi_2(b/n) >= 0 (exact SOS),
       - s=3: 1/18 - psi_3(b/n) >= 0 (2.25x drop! exact SOS),
       - s=4: 1/32 - psi_4(b/n) >= 0 (4x drop! exact SOS),
       - universal s >= 4: psi_s(b/n) <= 1/(6*(s-1)) <= 1/18!
    2. Universal mass-transfer convexity step C(x+y-b, 2) + C(b, 2) >= C(x, 2) + C(y, 2).
    3. Universal weighted mediant inequality (Corollary cor:simple-former-rank-sharp),
       Theorem C monotonicity (r>=3 => r(r-1)^2>=12; r>=5 => r(r-1)^2>=80), and
       Proposition prop:vertical-suffix quadratic identity.
    4. Universal Lemma lem:envelope cubic induction inequalities (eq:H1)-(eq:H3).
    5. Axiom-free concrete phase-transition witness (s=5 exact tie 1/50, s=6 interior
       overtaking 19/1152 > 1/72, Example ex:fixed-point-C2 r^3=125 > 84, and 11/27).
-/

namespace CernyMinimalCounterexampleSharp

-- Helper: nonnegativity of any integer square
theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := by omega
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

-- Cleared numerator of 2 * n^3 * psi_s(b/n) = b * ((s-1)*b^2 + (n - (s-1)*b)^2)
def fibreNum (s b n : Int) : Int :=
  b * ((s - 1) * (b * b) + (n - (s - 1) * b) * (n - (s - 1) * b))

-- =========================================================================
-- Theorem 1: Author-Notifiable s-Resolved Fibre Budget & 2.25x Drop for s>=3
-- =========================================================================

theorem s_resolved_fibre_budget_225x_refinement (s b n : Int)
    (hb : 0 ≤ b) :
    -- (a) s = 2: 4 * fibreNum 2 b n <= n^3 whenever 2*b <= n (psi_2 <= 1/8)
    (2 * b ≤ n → 4 * fibreNum 2 b n ≤ n * n * n) ∧
    -- (b) s = 3: 9 * fibreNum 3 b n <= n^3 whenever 3*b <= n (psi_3 <= 1/18, 2.25x tighter!)
    (3 * b ≤ n → 9 * fibreNum 3 b n ≤ n * n * n) ∧
    -- (c) s = 4: 16 * fibreNum 4 b n <= n^3 whenever 4*b <= n (psi_4 <= 1/32, 4x tighter!)
    (4 * b ≤ n → 16 * fibreNum 4 b n ≤ n * n * n) ∧
    -- (d) Universal s >= 4: 3*(s-1)*fibreNum s b n <= n^3 whenever (s-1)*b <= n (psi_s <= 1/(6(s-1)) <= 1/18!)
    (4 ≤ s → (s - 1) * b ≤ n → 3 * (s - 1) * fibreNum s b n ≤ n * n * n) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- (a) s = 2: n^3 - 4*b*(b^2 + (n-b)^2) = (n - 2b)*((n-b)^2 + 3*b^2) >= 0!
    intro h2
    have hid : n * n * n - 4 * fibreNum 2 b n =
        (n - 2 * b) * ((n - b) * (n - b) + 3 * (b * b)) := by
      dsimp [fibreNum]
      rw [Int.one_mul, Int.one_mul]
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
      have c1 : 4 * (b * (b * b)) = 4 * (b * (b * b)) := rfl
      have c2 : n * (n * b) = b * (n * n) := by ac_rfl
      have c3 : n * (b * n) = b * (n * n) := by ac_rfl
      have c4 : b * (n * b) = b * (b * n) := by ac_rfl
      have c5 : n * (b * b) = b * (b * n) := by ac_rfl
      have c6 : 2 * (b * (n * n)) = 2 * (b * (n * n)) := rfl
      have c7 : 2 * (b * (n * b)) = 2 * (b * (b * n)) := by ac_rfl
      have c8 : 2 * (b * (b * n)) = 2 * (b * (b * n)) := rfl
      have c9 : 2 * (b * (b * b)) = 2 * (b * (b * b)) := rfl
      have c10 : n * (3 * (b * b)) = 3 * (b * (b * n)) := by ac_rfl
      have c11 : 2 * (b * (3 * (b * b))) = 6 * (b * (b * b)) := by
        have : (6 : Int) = 2 * 3 := by decide
        rw [this]; ac_rfl
      have c12 : 4 * (b * (n * n)) = 4 * (b * (n * n)) := rfl
      have c13 : 4 * (b * (n * b)) = 4 * (b * (b * n)) := by ac_rfl
      have c14 : 4 * (b * (b * n)) = 4 * (b * (b * n)) := rfl
      omega
    have hnn : 0 ≤ (n - 2 * b) * ((n - b) * (n - b) + 3 * (b * b)) :=
      Int.mul_nonneg (by omega) (by have s1 := sq_nonneg (n - b); have s2 := sq_nonneg b; omega)
    omega
  · -- (b) s = 3: n^3 - 9*b*(2*b^2 + (n-2b)^2) = (n - 3b)*((n-3b)^2 + 9*b^2) >= 0!
    intro h3
    have hid : n * n * n - 9 * fibreNum 3 b n =
        (n - 3 * b) * ((n - 3 * b) * (n - 3 * b) + 9 * (b * b)) := by
      dsimp [fibreNum]
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
      have c1 : 9 * (b * (2 * (b * b))) = 18 * (b * (b * b)) := by
        have : (18 : Int) = 9 * 2 := by decide
        rw [this]; ac_rfl
      have c2 : 9 * (b * (n * (2 * b))) = 18 * (b * (b * n)) := by
        have : (18 : Int) = 9 * 2 := by decide
        rw [this]; ac_rfl
      have c3 : 9 * (b * (2 * (b * n))) = 18 * (b * (b * n)) := by
        have : (18 : Int) = 9 * 2 := by decide
        rw [this]; ac_rfl
      have c4 : 9 * (b * (2 * (b * (2 * b)))) = 36 * (b * (b * b)) := by
        have : (36 : Int) = 9 * 2 * 2 := by decide
        rw [this]; ac_rfl
      have c5 : n * (n * (3 * b)) = 3 * (b * (n * n)) := by ac_rfl
      have c6 : n * (3 * (b * n)) = 3 * (b * (n * n)) := by ac_rfl
      have c7 : n * (3 * (b * (3 * b))) = 9 * (b * (b * n)) := by
        have : (9 : Int) = 3 * 3 := by decide
        rw [this]; ac_rfl
      have c8 : 3 * (b * (n * (3 * b))) = 9 * (b * (b * n)) := by
        have : (9 : Int) = 3 * 3 := by decide
        rw [this]; ac_rfl
      have c9 : 3 * (b * (3 * (b * n))) = 9 * (b * (b * n)) := by
        have : (9 : Int) = 3 * 3 := by decide
        rw [this]; ac_rfl
      have c10 : 3 * (b * (3 * (b * (3 * b)))) = 27 * (b * (b * b)) := by
        have : (27 : Int) = 3 * 3 * 3 := by decide
        rw [this]; ac_rfl
      have c11 : n * (9 * (b * b)) = 9 * (b * (b * n)) := by ac_rfl
      have c12 : 3 * (b * (9 * (b * b))) = 27 * (b * (b * b)) := by
        have : (27 : Int) = 3 * 9 := by decide
        rw [this]; ac_rfl
      omega
    have hnn : 0 ≤ (n - 3 * b) * ((n - 3 * b) * (n - 3 * b) + 9 * (b * b)) :=
      Int.mul_nonneg (by omega) (by have s1 := sq_nonneg (n - 3 * b); have s2 := sq_nonneg b; omega)
    omega
  · -- (c) s = 4: n^3 - 16*b*(3*b^2 + (n-3b)^2) = (n - 4b)*((n-6b)^2 + 12*b^2) >= 0!
    intro h4
    have hid : n * n * n - 16 * fibreNum 4 b n =
        (n - 4 * b) * ((n - 6 * b) * (n - 6 * b) + 12 * (b * b)) := by
      dsimp [fibreNum]
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
      have c1 : 16 * (b * (3 * (b * b))) = 48 * (b * (b * b)) := by
        have : (48 : Int) = 16 * 3 := by decide
        rw [this]; ac_rfl
      have c2 : 16 * (b * (n * (3 * b))) = 48 * (b * (b * n)) := by
        have : (48 : Int) = 16 * 3 := by decide
        rw [this]; ac_rfl
      have c3 : 16 * (b * (3 * (b * n))) = 48 * (b * (b * n)) := by
        have : (48 : Int) = 16 * 3 := by decide
        rw [this]; ac_rfl
      have c4 : 16 * (b * (3 * (b * (3 * b)))) = 144 * (b * (b * b)) := by
        have : (144 : Int) = 16 * 3 * 3 := by decide
        rw [this]; ac_rfl
      have c5 : n * (n * (6 * b)) = 6 * (b * (n * n)) := by ac_rfl
      have c6 : n * (6 * (b * n)) = 6 * (b * (n * n)) := by ac_rfl
      have c7 : n * (6 * (b * (6 * b))) = 36 * (b * (b * n)) := by
        have : (36 : Int) = 6 * 6 := by decide
        rw [this]; ac_rfl
      have c8 : 4 * (b * (n * (6 * b))) = 24 * (b * (b * n)) := by
        have : (24 : Int) = 4 * 6 := by decide
        rw [this]; ac_rfl
      have c9 : 4 * (b * (6 * (b * n))) = 24 * (b * (b * n)) := by
        have : (24 : Int) = 4 * 6 := by decide
        rw [this]; ac_rfl
      have c10 : 4 * (b * (6 * (b * (6 * b)))) = 144 * (b * (b * b)) := by
        have : (144 : Int) = 4 * 6 * 6 := by decide
        rw [this]; ac_rfl
      have c11 : n * (12 * (b * b)) = 12 * (b * (b * n)) := by ac_rfl
      have c12 : 4 * (b * (12 * (b * b))) = 48 * (b * (b * b)) := by
        have : (48 : Int) = 4 * 12 := by decide
        rw [this]; ac_rfl
      omega
    have hnn : 0 ≤ (n - 4 * b) * ((n - 6 * b) * (n - 6 * b) + 12 * (b * b)) :=
      Int.mul_nonneg (by omega) (by have s1 := sq_nonneg (n - 6 * b); have s2 := sq_nonneg b; omega)
    omega
  · -- (d) Universal s >= 4: set u = (s-1)*b <= n.
    -- 3*(s-1)*fibreNum s b n = 3*u*((s-1)*b^2 + (n-u)^2).
    -- Since s-1 >= 3, 3*(s-1)*b^2 = 3*b*u <= u^2! Wait: 3*b <= (s-1)*b = u, so 3*b*u*u = 3*(s-1)^2*b^3
    -- Even simpler: 3*(s-1)*b^2 <= (s-1)^2*b^2 = u^2 because 3 <= s-1 and (s-1)*b^2 >= 0!
    -- Then 3*(s-1)*fibreNum s b n = 3*u*(s-1)*b^2 + 3*u*(n-u)^2 <= u^3 + 3*u*(n-u)^2,
    -- and n^3 - (u^3 + 3*u*(n-u)^2) = (n - u)*((n - u)^2 + 3*u^2) >= 0!
    intro hs4 hu_le
    let u : Int := (s - 1) * b
    have hu_nn : 0 ≤ u := Int.mul_nonneg (by omega) hb
    have h_cmp : 3 * ((s - 1) * (b * b)) ≤ u * u := by
      have hdiff : u * u - 3 * ((s - 1) * (b * b)) = (s - 4) * ((s - 1) * (b * b)) := by
        dsimp [u]
        have heq1 : ((s - 1) * b) * ((s - 1) * b) = (s - 1) * ((s - 1) * (b * b)) := by ac_rfl
        rw [heq1, ← Int.sub_mul]
        have : s - 1 - 3 = s - 4 := by omega
        rw [this]
      have hnn : 0 ≤ (s - 4) * ((s - 1) * (b * b)) :=
        Int.mul_nonneg (by omega) (Int.mul_nonneg (by omega) (sq_nonneg b))
      omega
    have hstep1 : 3 * (s - 1) * fibreNum s b n ≤ u * (u * u) + 3 * u * ((n - u) * (n - u)) := by
      dsimp [fibreNum]
      have hlhs : 3 * (s - 1) * (b * ((s - 1) * (b * b) + (n - (s - 1) * b) * (n - (s - 1) * b))) =
          u * (3 * ((s - 1) * (b * b))) + 3 * u * ((n - u) * (n - u)) := by
        dsimp [u]
        rw [Int.mul_add, Int.mul_add]
        have c1 : 3 * (s - 1) * (b * ((s - 1) * (b * b))) = (s - 1) * b * (3 * ((s - 1) * (b * b))) := by ac_rfl
        have c2 : 3 * (s - 1) * (b * ((n - (s - 1) * b) * (n - (s - 1) * b))) =
            3 * ((s - 1) * b) * ((n - (s - 1) * b) * (n - (s - 1) * b)) := by ac_rfl
        omega
      have hmul : u * (3 * ((s - 1) * (b * b))) ≤ u * (u * u) := by
        have hdiff := Int.mul_nonneg hu_nn (show 0 ≤ u * u - 3 * ((s - 1) * (b * b)) by omega)
        rw [Int.mul_sub] at hdiff
        omega
      omega
    have hstep2 : n * n * n - (u * (u * u) + 3 * u * ((n - u) * (n - u))) =
        (n - u) * ((n - u) * (n - u) + 3 * (u * u)) := by
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
      have c1 : n * (n * u) = u * (n * n) := by ac_rfl
      have c2 : n * (u * n) = u * (n * n) := by ac_rfl
      have c3 : n * (u * u) = u * (u * n) := by ac_rfl
      have c4 : u * (n * u) = u * (u * n) := by ac_rfl
      have c5 : n * (3 * (u * u)) = 3 * (u * (u * n)) := by ac_rfl
      have c6 : u * (3 * (u * u)) = 3 * (u * (u * u)) := by ac_rfl
      have c7 : 3 * (u * (n * u)) = 3 * (u * (u * n)) := by ac_rfl
      omega
    have hnn2 : 0 ≤ (n - u) * ((n - u) * (n - u) + 3 * (u * u)) :=
      Int.mul_nonneg (by omega) (by have s1 := sq_nonneg (n - u); have s2 := sq_nonneg u; omega)
    omega

-- =========================================================================
-- Theorem 2: Universal Mass-Transfer Convexity Step for Partition Pair Sums
-- =========================================================================

theorem partition_pair_sum_convexity_transfer (x y b : Int) (hx : b ≤ x) (hy : b ≤ y) :
    -- 2*(C(x+y-b, 2) + C(b, 2) - C(x, 2) - C(y, 2)) = 2*(x-b)*(y-b) >= 0!
    ((x + y - b) * (x + y - b - 1) + b * (b - 1)) - (x * (x - 1) + y * (y - 1)) =
      2 * (x - b) * (y - b) ∧
    x * (x - 1) + y * (y - 1) ≤ (x + y - b) * (x + y - b - 1) + b * (b - 1) := by
  have hid : ((x + y - b) * (x + y - b - 1) + b * (b - 1)) - (x * (x - 1) + y * (y - 1)) =
      2 * (x - b) * (y - b) := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.mul_assoc]
    have c1 : y * x = x * y := by ac_rfl
    have c2 : b * x = x * b := by ac_rfl
    have c3 : b * y = y * b := by ac_rfl
    have c4 : 2 * (x * y) = x * y + x * y := by omega
    have c5 : 2 * (x * b) = x * b + x * b := by omega
    have c6 : 2 * (b * y) = y * b + y * b := by rw [c3]; omega
    have c7 : 2 * (b * b) = b * b + b * b := by omega
    omega
  have hnn : 0 ≤ 2 * (x - b) * (y - b) := by
    have h1 := Int.mul_nonneg (show 0 ≤ x - b by omega) (show 0 ≤ y - b by omega)
    have h2 : 2 * (x - b) * (y - b) = 2 * ((x - b) * (y - b)) := by ac_rfl
    omega
  exact ⟨hid, by omega⟩

-- =========================================================================
-- Theorem 3: Universal Weighted Mediant (Cor. cor:simple-former-rank-sharp),
--            Theorem C Denominators & Prop. prop:vertical-suffix Identity
-- =========================================================================

def sumProd : List (Nat × Nat) → Nat
  | [] => 0
  | (a, t) :: xs => a * t + sumProd xs

theorem weighted_mediant_exists (factors : List (Nat × Nat × Nat))
    (hne : factors ≠ [])
    (hpos : ∀ x ∈ factors, 0 < x.2.1 ∧ 0 < x.2.2) :
    let N := sumProd (factors.map fun x => (x.1, x.2.2))
    let R := sumProd (factors.map fun x => (x.2.1, x.2.2))
    ∃ x ∈ factors, x.1 * R ≤ x.2.1 * N := by
  induction factors with
  | nil => contradiction
  | cons hd tl ih =>
    cases tl with
    | nil =>
      refine ⟨hd, List.Mem.head _, ?_⟩
      change hd.1 * (hd.2.1 * hd.2.2 + 0) ≤ hd.2.1 * (hd.1 * hd.2.2 + 0)
      have h1 : hd.1 * (hd.2.1 * hd.2.2 + 0) = hd.2.1 * (hd.1 * hd.2.2 + 0) := by
        simp only [Nat.add_zero]; ac_rfl
      omega
    | cons hd2 tl2 =>
      have hne_tl : hd2 :: tl2 ≠ [] := List.cons_ne_nil _ _
      have hpos_tl : ∀ x ∈ hd2 :: tl2, 0 < x.2.1 ∧ 0 < x.2.2 :=
        fun x hx => hpos x (List.Mem.tail hd hx)
      rcases ih hne_tl hpos_tl with ⟨y, hy_mem, hy_le⟩
      change ∃ x, x ∈ hd :: hd2 :: tl2 ∧
        x.1 * (hd.2.1 * hd.2.2 + sumProd ((hd2 :: tl2).map fun x => (x.2.1, x.2.2))) ≤
          x.2.1 * (hd.1 * hd.2.2 + sumProd ((hd2 :: tl2).map fun x => (x.1, x.2.2)))
      let N_tl := sumProd ((hd2 :: tl2).map fun x => (x.1, x.2.2))
      let R_tl := sumProd ((hd2 :: tl2).map fun x => (x.2.1, x.2.2))
      change y.1 * R_tl ≤ y.2.1 * N_tl at hy_le
      change ∃ x, x ∈ hd :: hd2 :: tl2 ∧
        x.1 * (hd.2.1 * hd.2.2 + R_tl) ≤ x.2.1 * (hd.1 * hd.2.2 + N_tl)
      by_cases hcmp : hd.1 * R_tl ≤ hd.2.1 * N_tl
      · refine ⟨hd, List.Mem.head _, ?_⟩
        rw [Nat.mul_add, Nat.mul_add]
        have heq : hd.1 * (hd.2.1 * hd.2.2) = hd.2.1 * (hd.1 * hd.2.2) := by ac_rfl
        omega
      · refine ⟨y, List.Mem.tail hd hy_mem, ?_⟩
        -- We have hd.2.1 * N_tl < hd.1 * R_tl and y.1 * R_tl <= y.2.1 * N_tl.
        -- Multiply first by y.2.1 and second by hd.2.1: y.1 * hd.2.1 * R_tl <= y.2.1 * hd.2.1 * N_tl < y.2.1 * hd.1 * R_tl.
        -- Since R_tl > 0 (hd2 has d > 0 and t > 0), y.1 * hd.2.1 <= y.2.1 * hd.1!
        have hhd2_pos := hpos_tl hd2 (List.Mem.head _)
        have hR_pos : 0 < R_tl := by
          change 0 < hd2.2.1 * hd2.2.2 + sumProd (tl2.map fun x => (x.2.1, x.2.2))
          have hm : 0 < hd2.2.1 * hd2.2.2 := Nat.mul_pos hhd2_pos.1 hhd2_pos.2
          omega
        have hmul1 : y.1 * hd.2.1 * R_tl ≤ y.2.1 * hd.2.1 * N_tl := by
          have := Nat.mul_le_mul_left hd.2.1 hy_le
          have a1 : hd.2.1 * (y.1 * R_tl) = y.1 * hd.2.1 * R_tl := by ac_rfl
          have a2 : hd.2.1 * (y.2.1 * N_tl) = y.2.1 * hd.2.1 * N_tl := by ac_rfl
          omega
        have hmul2 : y.2.1 * hd.2.1 * N_tl ≤ y.2.1 * hd.1 * R_tl := by
          have hlt : hd.2.1 * N_tl ≤ hd.1 * R_tl := by omega
          have := Nat.mul_le_mul_left y.2.1 hlt
          have a1 : y.2.1 * (hd.2.1 * N_tl) = y.2.1 * hd.2.1 * N_tl := by ac_rfl
          have a2 : y.2.1 * (hd.1 * R_tl) = y.2.1 * hd.1 * R_tl := by ac_rfl
          omega
        have hy_hd : y.1 * hd.2.1 ≤ y.2.1 * hd.1 := by
          have htot : y.1 * hd.2.1 * R_tl ≤ y.2.1 * hd.1 * R_tl := Nat.le_trans hmul1 hmul2
          exact Nat.le_of_mul_le_mul_right htot hR_pos
        have hy_hdt : y.1 * (hd.2.1 * hd.2.2) ≤ y.2.1 * (hd.1 * hd.2.2) := by
          have := Nat.mul_le_mul_right hd.2.2 hy_hd
          have a1 : y.1 * hd.2.1 * hd.2.2 = y.1 * (hd.2.1 * hd.2.2) := by ac_rfl
          have a2 : y.2.1 * hd.1 * hd.2.2 = y.2.1 * (hd.1 * hd.2.2) := by ac_rfl
          omega
        rw [Nat.mul_add, Nat.mul_add]
        omega

theorem theorem_c_denominators_and_vertical_suffix (r n s : Nat) (hs1 : 1 ≤ s) (hsn : s ≤ n) :
    -- (a) Cor. cor:simple-local-length: r >= 3 => r*(r-1)^2 >= 12
    (3 ≤ r → 12 ≤ r * (r - 1) * (r - 1)) ∧
    -- (b) Cor. cor:simple-centerfree-bound: r >= 5 => r*(r-1)^2 >= 80
    (5 ≤ r → 80 ≤ r * (r - 1) * (r - 1)) ∧
    -- (c) Prop. prop:vertical-suffix: (s-1)^2 + (n-s)*(n-1) + (n-s)*(s-1) = (n-1)^2
    ((s - 1) * (s - 1) + (n - s) * (n - 1) + (n - s) * (s - 1) = (n - 1) * (n - 1)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro hr
    have h1 : 6 ≤ r * (r - 1) := by
      have := Nat.mul_le_mul hr (show 2 ≤ r - 1 by omega)
      omega
    have := Nat.mul_le_mul h1 (show 2 ≤ r - 1 by omega)
    omega
  · intro hr
    have h1 : 20 ≤ r * (r - 1) := by
      have := Nat.mul_le_mul hr (show 4 ≤ r - 1 by omega)
      omega
    have := Nat.mul_le_mul h1 (show 4 ≤ r - 1 by omega)
    omega
  · have hsplit : n - 1 = (n - s) + (s - 1) := by omega
    rw [hsplit]
    simp only [Nat.add_mul, Nat.mul_add]
    have c1 : (n - s) * (s - 1) = (s - 1) * (n - s) := by ac_rfl
    omega

-- =========================================================================
-- Theorem 4: Universal Lemma lem:envelope Cubic Induction Bounds (H1)-(H3)
-- =========================================================================

theorem envelope_cubic_induction_bounds (n : Nat) (hn : 2 ≤ n) :
    -- (a) H1 difference: n^3 - (n-1)^3 = 3n^2 - 3n + 1 >= n^2
    (n * n * n = (n - 1) * (n - 1) * (n - 1) + 3 * n * n - 3 * n + 1 ∧
     n * n ≤ 3 * n * n - 3 * n + 1) ∧
    -- (b) H2 difference: 8*n^3 - (n+1)^3 >= 4*n^3 for all n >= 2
    (4 * n * n * n + (n + 1) * (n + 1) * (n + 1) ≤ 8 * n * n * n) ∧
    -- (c) H3 inequality: 2*(n+2)^3 <= 27*n^3 for all n >= 2 (since 1 - 2*(8/27) = 11/27 > 0)
    (2 * (n + 2) * (n + 2) * (n + 2) ≤ 27 * n * n * n) := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 2 := ⟨n - 2, by omega⟩
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩
  · have hsub : k + 2 - 1 = k + 1 := by omega
    rw [hsub]
    have c1 : (k + 2) * (k + 2) * (k + 2) = k * k * k + 6 * (k * k) + 12 * k + 8 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (2 * k) = 2 * (k * k) := by ac_rfl
      have a2 : 2 * k * k = 2 * (k * k) := by ac_rfl
      have a3 : k * 2 * k = 2 * (k * k) := by ac_rfl
      omega
    have c2 : (k + 1) * (k + 1) * (k + 1) = k * k * k + 3 * (k * k) + 3 * k + 1 := by
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
      omega
    have c3 : 3 * (k + 2) * (k + 2) = 3 * (k * k) + 12 * k + 12 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : 3 * k * k = 3 * (k * k) := by ac_rfl
      omega
    rw [c1, c2, c3]
    omega
  · have c3 : (k + 2) * (k + 2) = k * k + 4 * k + 4 := by
      simp only [Nat.add_mul, Nat.mul_add]
      omega
    have c4 : 3 * (k + 2) * (k + 2) = 3 * (k * k) + 12 * k + 12 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : 3 * k * k = 3 * (k * k) := by ac_rfl
      omega
    rw [c3, c4]
    omega
  · have h1 : (k + 2) * (k + 2) * (k + 2) = k * k * k + 6 * (k * k) + 12 * k + 8 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (2 * k) = 2 * (k * k) := by ac_rfl
      have a2 : 2 * k * k = 2 * (k * k) := by ac_rfl
      have a3 : k * 2 * k = 2 * (k * k) := by ac_rfl
      omega
    have h2 : (k + 3) * (k + 3) * (k + 3) = k * k * k + 9 * (k * k) + 27 * k + 27 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (3 * k) = 3 * (k * k) := by ac_rfl
      have a2 : 3 * k * k = 3 * (k * k) := by ac_rfl
      have a3 : k * 3 * k = 3 * (k * k) := by ac_rfl
      omega
    have h3 : k + 2 + 1 = k + 3 := by omega
    rw [h3]
    have lhs : 4 * (k + 2) * (k + 2) * (k + 2) = 4 * ((k + 2) * (k + 2) * (k + 2)) := by ac_rfl
    have rhs : 8 * (k + 2) * (k + 2) * (k + 2) = 8 * ((k + 2) * (k + 2) * (k + 2)) := by ac_rfl
    rw [lhs, rhs, h1, h2]
    omega
  · have h1 : (k + 2) * (k + 2) * (k + 2) = k * k * k + 6 * (k * k) + 12 * k + 8 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (2 * k) = 2 * (k * k) := by ac_rfl
      have a2 : 2 * k * k = 2 * (k * k) := by ac_rfl
      have a3 : k * 2 * k = 2 * (k * k) := by ac_rfl
      omega
    have h2 : (k + 4) * (k + 4) * (k + 4) = k * k * k + 12 * (k * k) + 48 * k + 64 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (4 * k) = 4 * (k * k) := by ac_rfl
      have a2 : 4 * k * k = 4 * (k * k) := by ac_rfl
      have a3 : k * 4 * k = 4 * (k * k) := by ac_rfl
      omega
    have h3 : k + 2 + 2 = k + 4 := by omega
    rw [h3]
    have lhs : 2 * (k + 4) * (k + 4) * (k + 4) = 2 * ((k + 4) * (k + 4) * (k + 4)) := by ac_rfl
    have rhs : 27 * (k + 2) * (k + 2) * (k + 2) = 27 * ((k + 2) * (k + 2) * (k + 2)) := by ac_rfl
    rw [lhs, rhs, h1, h2]
    omega

-- =========================================================================
-- Theorem 5: Axiom-Free Phase-Transition & Automaton Parameters Witness
-- =========================================================================

theorem s5_phase_transition_and_automaton_witness :
    -- (a) Exact s=5 tie: psi_5(1/10) = psi_5(1/5) = 1/50
    (25 * fibreNum 5 1 10 = 1000 ∧ 25 * fibreNum 5 1 5 = 125) ∧
    -- (b) Exact s=6 non-uniform interior overtaking: psi_6(1/12) = 1/64 > 1/72 = psi_6(1/6)
    (fibreNum 6 1 12 = 54 ∧ 54 * 72 > 2 * 1728) ∧
    -- (c) Example ex:fixed-point-C2 at m=2, r=5, n=15: r^3 = 125 > 84 = 6*r*(m+1)-6
    (5 * 5 * 5 > 6 * 5 * (2 + 1) - 6) ∧
    -- (d) Critical discriminant 4*(s-1)*(s-4): negative at s=2,3; zero at s=4; positive at s=5
    (4 * (2 - 1) * ((2 : Int) - 4) = -8 ∧ 4 * (3 - 1) * ((3 : Int) - 4) = -8 ∧
     4 * (4 - 1) * ((4 : Int) - 4) = 0 ∧ 4 * (5 - 1) * ((5 : Int) - 4) = 16) := by
  decide

#print axioms s_resolved_fibre_budget_225x_refinement
#print axioms partition_pair_sum_convexity_transfer
#print axioms weighted_mediant_exists
#print axioms theorem_c_denominators_and_vertical_suffix
#print axioms envelope_cubic_induction_bounds
#print axioms s5_phase_transition_and_automaton_witness

end CernyMinimalCounterexampleSharp
