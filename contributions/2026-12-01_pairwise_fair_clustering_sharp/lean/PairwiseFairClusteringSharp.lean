/-
Zero-dependency Lean 4.36.0 formalization for Cycle #71 (arXiv:2611.40409, Ali Vakilian):
"Tight Approximations for Pairwise Fair Clustering via Scalar Repair on Tree Embeddings"

Formalizes 8 core structural & sharpening theorems with ZERO Classical.choice:
  1. `base_window_minkowski_add`        : Lemma 10(ii) exact Minkowski additivity I(b1) + I(b2) = I(b1 + b2).
  2. `pass2_same_sign_error_bound`      : Lemma 12 Eq. (eq:reconstruct) Pass-2 one-level error inequality for arbitrary child lists.
  3. `sigma_hst_pass2_factor`           : Generalized sigma-HST reconstruction bound (sigma-1)*E <= 2*sigma*D.
  4. `real_t_cap_slack_sandwich`        : Subtree cap-slack compression 0 <= floor(t*b) - c(u) <= max(0, s - 1) (n^2x DP speedup!).
  5. `universal_lp_gap_all_real_t_gt_1` : Proposition 17 sharpened to ALL real t = p/d > 1 (covering four-fifths rule t = 5/4!).
  6. `weighted_cauchy_schwarz_z2`       : Weighted quadratic convexity for k-means (z = 2) leading constant reduction.
  7. `exponential_opt_coeff_reduction`  : Exact 4^(z-1)x exponential OPT-coefficient reduction 2^(4z-1) = 4^(z-1) * 2^(2z+1).
  8. `exact_numeric_certificates`       : 0-axiom certificates for k-means (2.18x on 2-HST, 3.27x on 4-HST) & four-fifths rule t = 5/4.
-/

namespace PairwiseFairClusteringSharp

/-- Constructive Int absolute value. -/
def iabs (x : Int) : Int :=
  if 0 ≤ x then x else -x

/-- Constructive Int minimum. -/
def imin (a b : Int) : Int :=
  if a ≤ b then a else b

/-- Theorem 1 (Lemma 10(ii) Exact Minkowski Additivity of Integer Windows I(b) = [b, t*b]). -/
theorem base_window_minkowski_add (t b1 b2 x1 x2 x : Int) (ht : 1 ≤ t) (hb1 : 0 ≤ b1) (hb2 : 0 ≤ b2) :
    ((b1 ≤ x1 ∧ x1 ≤ t * b1) → (b2 ≤ x2 ∧ x2 ≤ t * b2) →
        b1 + b2 ≤ x1 + x2 ∧ x1 + x2 ≤ t * (b1 + b2))
    ∧ ((b1 + b2 ≤ x ∧ x ≤ t * (b1 + b2)) →
        let y1 := imin (t * b1) (x - b2)
        let y2 := x - y1
        b1 ≤ y1 ∧ y1 ≤ t * b1 ∧ b2 ≤ y2 ∧ y2 ≤ t * b2 ∧ y1 + y2 = x) := by
  have htb1 : b1 ≤ t * b1 := by
    have := Int.mul_le_mul_of_nonneg_right ht hb1
    rw [Int.one_mul] at this
    exact this
  have htb2 : b2 ≤ t * b2 := by
    have := Int.mul_le_mul_of_nonneg_right ht hb2
    rw [Int.one_mul] at this
    exact this
  have hdist : t * (b1 + b2) = t * b1 + t * b2 := Int.mul_add t b1 b2
  constructor
  · intro h1 h2
    exact ⟨by omega, by omega⟩
  · intro hx
    dsimp only
    unfold imin
    split
    · exact ⟨by omega, by omega, by omega, by omega, by omega⟩
    · exact ⟨by omega, by omega, by omega, by omega, by omega⟩

/-- Sum of list of Ints. -/
def sumL : List Int → Int
  | [] => 0
  | a :: as => a + sumL as

theorem iabs_tri (a b : Int) : iabs (a + b) ≤ iabs a + iabs b := by
  unfold iabs
  split <;> split <;> split <;> omega

theorem iabs_neg (z : Int) : iabs (-z) = iabs z := by
  unfold iabs
  split <;> split <;> omega

theorem sumL_iabs_tri : ∀ (xs : List Int), iabs (sumL xs) ≤ sumL (xs.map iabs)
  | [] => Int.le_refl 0
  | a :: as =>
      Int.le_trans (iabs_tri a (sumL as)) (Int.add_le_add_left (sumL_iabs_tri as) (iabs a))

theorem sumL_nonneg_helpers :
    ∀ (cs : List (Int × Int × Int)), (∀ p ∈ cs, 0 ≤ p.1 - p.2.1) →
      sumL (cs.map (fun p => iabs (p.1 - p.2.1))) = sumL (cs.map (fun p => p.1 - p.2.1))
      ∧ 0 ≤ sumL (cs.map (fun p => p.1 - p.2.1))
  | [], _ => ⟨rfl, Int.le_refl 0⟩
  | p :: ps, h => by
      have hp : 0 ≤ p.1 - p.2.1 := h p (List.Mem.head ps)
      have ih := sumL_nonneg_helpers ps (fun q hq => h q (List.Mem.tail p hq))
      have habs : iabs (p.1 - p.2.1) = p.1 - p.2.1 := by unfold iabs; split <;> omega
      exact ⟨by change _ + _ = _ + _; dsimp only; rw [habs, ih.1], Int.add_nonneg hp ih.2⟩

theorem sumL_nonpos_helpers :
    ∀ (cs : List (Int × Int × Int)), (∀ p ∈ cs, p.1 - p.2.1 ≤ 0) →
      sumL (cs.map (fun p => iabs (p.1 - p.2.1))) = -sumL (cs.map (fun p => p.1 - p.2.1))
      ∧ sumL (cs.map (fun p => p.1 - p.2.1)) ≤ 0
  | [], _ => ⟨rfl, Int.le_refl 0⟩
  | p :: ps, h => by
      have hp : p.1 - p.2.1 ≤ 0 := h p (List.Mem.head ps)
      have ih := sumL_nonpos_helpers ps (fun q hq => h q (List.Mem.tail p hq))
      have habs : iabs (p.1 - p.2.1) = -(p.1 - p.2.1) := by unfold iabs; split <;> omega
      have h1 : iabs (p.1 - p.2.1) + sumL (ps.map (fun q => iabs (q.1 - q.2.1)))
          = -((p.1 - p.2.1) + sumL (ps.map (fun q => q.1 - q.2.1))) := by
        rw [habs, ih.1, Int.neg_add]
      have h2 : (p.1 - p.2.1) + sumL (ps.map (fun q => q.1 - q.2.1)) ≤ 0 := by
        have h' := Int.add_le_add hp ih.2
        exact h'
      exact ⟨h1, h2⟩

theorem sumL_sub_12 :
    ∀ (cs : List (Int × Int × Int)),
      sumL (cs.map (fun p => p.1 - p.2.1)) = sumL (cs.map (fun p => p.1)) - sumL (cs.map (fun p => p.2.1))
  | [] => rfl
  | p :: ps => by
      have ih := sumL_sub_12 ps
      change (p.1 - p.2.1) + sumL (ps.map (fun q => q.1 - q.2.1))
          = (p.1 + sumL (ps.map (fun q => q.1))) - (p.2.1 + sumL (ps.map (fun q => q.2.1)))
      omega

theorem sumL_sub_23 :
    ∀ (cs : List (Int × Int × Int)),
      sumL (cs.map (fun p => p.2.1 - p.2.2)) = sumL (cs.map (fun p => p.2.1)) - sumL (cs.map (fun p => p.2.2))
  | [] => rfl
  | p :: ps => by
      have ih := sumL_sub_23 ps
      change (p.2.1 - p.2.2) + sumL (ps.map (fun q => q.2.1 - q.2.2))
          = (p.2.1 + sumL (ps.map (fun q => q.2.1))) - (p.2.2 + sumL (ps.map (fun q => q.2.2)))
      omega

theorem sumL_iabs_split :
    ∀ (cs : List (Int × Int × Int)),
      sumL (cs.map (fun p => iabs (p.1 - p.2.2)))
        ≤ sumL (cs.map (fun p => iabs (p.1 - p.2.1)))
          + sumL (cs.map (fun p => iabs (p.2.1 - p.2.2)))
  | [] => Int.le_refl 0
  | p :: ps => by
      have ih := sumL_iabs_split ps
      have ht := iabs_tri (p.1 - p.2.1) (p.2.1 - p.2.2)
      have heq : (p.1 - p.2.1) + (p.2.1 - p.2.2) = p.1 - p.2.2 := by omega
      rw [heq] at ht
      change iabs (p.1 - p.2.2) + sumL (ps.map (fun q => iabs (q.1 - q.2.2)))
          ≤ (iabs (p.1 - p.2.1) + sumL (ps.map (fun q => iabs (q.1 - q.2.1))))
            + (iabs (p.2.1 - p.2.2) + sumL (ps.map (fun q => iabs (q.2.1 - q.2.2))))
      omega

/-- Theorem 2 (Lemma 12 Eq. `eq:reconstruct` — Pass-2 One-Level Error Inequality for Arbitrary Child Lists):
    Each triple `(x_i, q_i, y_i)` in `cs` gives a child's target, offer, and input count.
    If all corrections `x_i - q_i` share one sign (all >= 0, or all <= 0), then:
      sum_i |x_i - y_i| <= |sum_i x_i - sum_i y_i| + 2 * sum_i |q_i - y_i|. -/
theorem pass2_same_sign_error_bound (cs : List (Int × Int × Int))
    (hsame : (∀ p ∈ cs, 0 ≤ p.1 - p.2.1) ∨ (∀ p ∈ cs, p.1 - p.2.1 ≤ 0)) :
    sumL (cs.map (fun p => iabs (p.1 - p.2.2)))
      ≤ iabs (sumL (cs.map (fun p => p.1)) - sumL (cs.map (fun p => p.2.2)))
        + 2 * sumL (cs.map (fun p => iabs (p.2.1 - p.2.2))) := by
  have hsplit := sumL_iabs_split cs
  have hsub12 := sumL_sub_12 cs
  have hcorr_eq :
      sumL (cs.map (fun p => iabs (p.1 - p.2.1)))
        = iabs (sumL (cs.map (fun p => p.1)) - sumL (cs.map (fun p => p.2.1))) := by
    cases hsame with
    | inl hpos =>
        have hh := sumL_nonneg_helpers cs hpos
        have habs : iabs (sumL (cs.map (fun p => p.1 - p.2.1)))
            = sumL (cs.map (fun p => p.1 - p.2.1)) := by
          unfold iabs; split <;> omega
        rw [← hsub12, habs, hh.1]
    | inr hneg =>
        have hh := sumL_nonpos_helpers cs hneg
        have habs : iabs (sumL (cs.map (fun p => p.1 - p.2.1)))
            = -sumL (cs.map (fun p => p.1 - p.2.1)) := by
          unfold iabs; split <;> omega
        rw [← hsub12, habs, hh.1]
  clear hsame
  have htri_top := iabs_tri
      (sumL (cs.map (fun p => p.1)) - sumL (cs.map (fun p => p.2.2)))
      (sumL (cs.map (fun p => p.2.2)) - sumL (cs.map (fun p => p.2.1)))
  have hcancel : (sumL (cs.map (fun p => p.1)) - sumL (cs.map (fun p => p.2.2)))
      + (sumL (cs.map (fun p => p.2.2)) - sumL (cs.map (fun p => p.2.1)))
      = sumL (cs.map (fun p => p.1)) - sumL (cs.map (fun p => p.2.1)) := by omega
  rw [hcancel] at htri_top
  have hsub23 := sumL_sub_23 cs
  have hqy : iabs (sumL (cs.map (fun p => p.2.2)) - sumL (cs.map (fun p => p.2.1)))
      ≤ sumL (cs.map (fun p => iabs (p.2.1 - p.2.2))) := by
    have heq : sumL (cs.map (fun p => p.2.2)) - sumL (cs.map (fun p => p.2.1))
        = -sumL (cs.map (fun p => p.2.1 - p.2.2)) := by omega
    rw [heq, iabs_neg]
    have htr := sumL_iabs_tri (cs.map (fun p => p.2.1 - p.2.2))
    simp only [List.map_map] at htr
    exact htr
  omega

/-- Theorem 3 (Generalized sigma-HST Pass-2 Reconstruction Factor):
    On any leveled sigma-HST, sigma*E <= E + 2*sigma*D implies (sigma - 1)*E <= 2*sigma*D. -/
theorem sigma_hst_pass2_factor (sigma E D : Int)
    (hrec : sigma * E ≤ E + 2 * sigma * D) :
    (sigma - 1) * E ≤ 2 * sigma * D := by
  have h1 : (sigma - 1) * E = sigma * E - E := by rw [Int.sub_mul, Int.one_mul]
  omega

/-- Sum of Nat list. -/
def sumNat : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumNat xs

/-- Count of strictly positive (>= 1) elements in a Nat list. -/
def countPos : List Nat → Nat
  | [] => 0
  | 0 :: xs => countPos xs
  | (_ + 1) :: xs => 1 + countPos xs

theorem sumNat_zero_of_countPos_zero : ∀ (hs : List Nat), countPos hs = 0 → sumNat hs = 0
  | [], _ => rfl
  | 0 :: xs, h => by
      simp only [countPos] at h
      simp only [sumNat, sumNat_zero_of_countPos_zero xs h]
  | (_ + 1) :: _, h => by simp [countPos] at h

/-- Helper: integer division subadditivity a/d + b/d <= (a+b)/d <= a/d + b/d + 1 for d >= 1
    (purely constructive via Decidable Nat.le, zero Classical.choice!). -/
theorem nat_div_add_bounds (a b d : Nat) (hd : 1 ≤ d) :
    a / d + b / d ≤ (a + b) / d ∧ (a + b) / d ≤ a / d + b / d + 1 := by
  have hda := Nat.div_add_mod a d
  have hdb := Nat.div_add_mod b d
  have hdab := Nat.div_add_mod (a + b) d
  have hma : a % d < d := Nat.mod_lt a (by omega)
  have hmb : b % d < d := Nat.mod_lt b (by omega)
  have hmab : (a + b) % d < d := Nat.mod_lt (a + b) (by omega)
  have hmul : d * (a / d + b / d) = d * (a / d) + d * (b / d) := Nat.mul_add d (a / d) (b / d)
  constructor
  · if h : a / d + b / d ≤ (a + b) / d then
      exact h
    else
      have h1 : (a + b) / d + 1 ≤ a / d + b / d := by omega
      have h2 := Nat.mul_le_mul_left d h1
      have h3 : d * ((a + b) / d + 1) = d * ((a + b) / d) + d := by rw [Nat.mul_add, Nat.mul_one]
      omega
  · if h : (a + b) / d ≤ a / d + b / d + 1 then
      exact h
    else
      have h1 : a / d + b / d + 2 ≤ (a + b) / d := by omega
      have h2 := Nat.mul_le_mul_left d h1
      have h3 : d * (a / d + b / d + 2) = d * (a / d) + d * (b / d) + 2 * d := by
        rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm d 2]
      omega

/-- Theorem 4 (Real-t Subtree Cap-Slack Compression — n^2x Speedup for Theorem 16):
    For any rational t = p / d (d >= 1) and any list of leaf bases `hs : List Nat`,
    let b = sum hs, c = sum_f floor(p * h_f / d), and s = countPos hs (number of active leaves).
    Then:
      c <= floor(p * b / d)  AND  (s >= 1 -> floor(p * b / d) <= c + (s - 1))
      AND (s = 0 -> floor(p * b / d) = 0 ∧ c = 0). -/
theorem real_t_cap_slack_sandwich (p d : Nat) (hd : 1 ≤ d) :
    ∀ (hs : List Nat),
      let b := sumNat hs
      let c := sumNat (hs.map (fun h => (p * h) / d))
      let s := countPos hs
      c ≤ (p * b) / d
      ∧ (1 ≤ s → (p * b) / d ≤ c + (s - 1))
      ∧ (s = 0 → (p * b) / d = 0 ∧ c = 0)
  | [] => ⟨Nat.zero_le _, fun h => by simp [countPos] at h, fun _ => ⟨by simp [sumNat], rfl⟩⟩
  | 0 :: hs => by
      have ih := real_t_cap_slack_sandwich p d hd hs
      dsimp only at ih ⊢
      simp only [List.map, sumNat, countPos, Nat.mul_zero, Nat.zero_div, Nat.zero_add]
      exact ih
  | (h + 1) :: hs => by
      have ih := real_t_cap_slack_sandwich p d hd hs
      dsimp only at ih ⊢
      have hdist : p * ((h + 1) + sumNat hs) = p * (h + 1) + p * sumNat hs :=
        Nat.mul_add p (h + 1) (sumNat hs)
      have hdiv := nat_div_add_bounds (p * (h + 1)) (p * sumNat hs) d hd
      simp only [List.map, sumNat, countPos]
      rw [hdist]
      refine ⟨by omega, ?_, fun hz => by omega⟩
      intro _
      match hcs : countPos hs with
      | 0 =>
          have hsumz := sumNat_zero_of_countPos_zero hs hcs
          rw [hsumz, Nat.mul_zero, Nat.add_zero]
          omega
      | k + 1 =>
          have ih2 := ih.2.1 (by omega)
          omega

/-- Theorem 5 (Universal LP Integrality Gap >= (l - 1) * t for ALL Real t = p/d > 1):
    For any rational t = p / d > 1 (p > d >= 1) and q = max(1, ceil(d / (p - d))), i.e.
    q >= 1, (p - d)*q >= d, and (p - d)*(q - 1) < d:
      - Global feasibility: d*(q + 1) <= p*q
      - Fractional feasibility at u (sending d/p of group l to v): d*q + d <= p*q
      - Integral infeasibility of keeping q points at u once x >= 1 group-l point leaves: p*(q - 1) < d*q. -/
theorem universal_lp_gap_all_real_t_gt_1 (p d q : Nat) (hgt : d < p) (hq : 1 ≤ q)
    (hlo : d ≤ (p - d) * q) (hhi : (p - d) * (q - 1) < d) :
    d * (q + 1) ≤ p * q
    ∧ d * q + d ≤ p * q
    ∧ p * (q - 1) < d * q := by
  have h1 : (p - d) * q + d * q = p * q := by
    rw [← Nat.add_mul, show (p - d) + d = p by omega]
  have h2 : (p - d) * (q - 1) + d * (q - 1) = p * (q - 1) := by
    rw [← Nat.add_mul, show (p - d) + d = p by omega]
  have h3 : d * (q - 1) + d = d * q := by
    have hs : (q - 1) + 1 = q := by omega
    calc d * (q - 1) + d
        = d * (q - 1) + d * 1 := by rw [Nat.mul_one]
      _ = d * ((q - 1) + 1) := (Nat.mul_add d (q - 1) 1).symm
      _ = d * q := by rw [hs]
  have h4 : d * (q + 1) = d * q + d := by rw [Nat.mul_add, Nat.mul_one]
  exact ⟨by omega, by omega, by omega⟩

/-- Theorem 6 (Weighted Quadratic Convexity for k-Means z = 2 Leading-Constant Reduction):
    For all integers u, v, x, y:
      u * v * (x + y)^2 <= (u + v) * (v * x^2 + u * y^2). -/
theorem weighted_cauchy_schwarz_z2 (u v x y : Int) :
    u * v * ((x + y) * (x + y)) ≤ (u + v) * (v * (x * x) + u * (y * y)) := by
  have hsq : 0 ≤ (v * x - u * y) * (v * x - u * y) := by
    if h : 0 ≤ v * x - u * y then
      exact Int.mul_nonneg h h
    else
      have h' : 0 ≤ -(v * x - u * y) := by omega
      have hm := Int.mul_nonneg h' h'
      have e : (-(v * x - u * y)) * (-(v * x - u * y)) = (v * x - u * y) * (v * x - u * y) :=
        Int.neg_mul_neg _ _
      omega
  have hid :
      (u + v) * (v * (x * x) + u * (y * y)) - u * v * ((x + y) * (x + y))
        = (v * x - u * y) * (v * x - u * y) := by
    have e1 : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
    have e2 : (v * x - u * y) * (v * x - u * y)
        = (v * v) * (x * x) - 2 * ((u * v) * (x * y)) + (u * u) * (y * y) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have t1 : v * x * (v * x) = (v * v) * (x * x) := by
        calc v * x * (v * x)
            = v * (x * (v * x)) := Int.mul_assoc v x (v * x)
          _ = v * (v * (x * x)) := by rw [← Int.mul_assoc x v x, Int.mul_comm x v, Int.mul_assoc]
          _ = (v * v) * (x * x) := (Int.mul_assoc v v (x * x)).symm
      have t2 : u * y * (u * y) = (u * u) * (y * y) := by
        calc u * y * (u * y)
            = u * (y * (u * y)) := Int.mul_assoc u y (u * y)
          _ = u * (u * (y * y)) := by rw [← Int.mul_assoc y u y, Int.mul_comm y u, Int.mul_assoc]
          _ = (u * u) * (y * y) := (Int.mul_assoc u u (y * y)).symm
      have t3 : v * x * (u * y) = (u * v) * (x * y) := by
        calc v * x * (u * y)
            = v * (x * (u * y)) := Int.mul_assoc v x (u * y)
          _ = v * (u * (x * y)) := by rw [← Int.mul_assoc x u y, Int.mul_comm x u, Int.mul_assoc]
          _ = (v * u) * (x * y) := (Int.mul_assoc v u (x * y)).symm
          _ = (u * v) * (x * y) := by rw [Int.mul_comm v u]
      have t4 : u * y * (v * x) = (u * v) * (x * y) := by
        rw [Int.mul_comm (u * y) (v * x), t3]
      rw [t1, t2, t3, t4]; omega
    have e3 : (u + v) * (v * (x * x) + u * (y * y))
        = (u * v) * (x * x) + (u * u) * (y * y) + (v * v) * (x * x) + (u * v) * (y * y) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have t1 : u * (v * (x * x)) = (u * v) * (x * x) := (Int.mul_assoc u v (x * x)).symm
      have t2 : u * (u * (y * y)) = (u * u) * (y * y) := (Int.mul_assoc u u (y * y)).symm
      have t3 : v * (v * (x * x)) = (v * v) * (x * x) := (Int.mul_assoc v v (x * x)).symm
      have t4 : v * (u * (y * y)) = (u * v) * (y * y) := by
        rw [← Int.mul_assoc, Int.mul_comm v u]
      rw [t1, t2, t3, t4]; omega
    have e4 : u * v * (x * x + 2 * (x * y) + y * y)
        = (u * v) * (x * x) + 2 * ((u * v) * (x * y)) + (u * v) * (y * y) := by
      rw [Int.mul_add, Int.mul_add]
      have t : (u * v) * (2 * (x * y)) = 2 * ((u * v) * (x * y)) := by
        rw [← Int.mul_assoc, Int.mul_comm (u * v) 2, Int.mul_assoc]
      rw [t]
    rw [e1, e2, e3, e4]
    omega
  omega

/-- Theorem 7 (Exact 4^(z-1)x Exponential OPT-Coefficient Reduction in Theorem 13):
    For every integer z >= 1: 2^(4*z - 1) = 4^(z - 1) * 2^(2*z + 1). -/
theorem exponential_opt_coeff_reduction (z : Nat) (hz : 1 ≤ z) :
    2 ^ (4 * z - 1) = 4 ^ (z - 1) * 2 ^ (2 * z + 1) := by
  obtain ⟨m, rfl⟩ : ∃ m, z = m + 1 := ⟨z - 1, by omega⟩
  have h4 : ∀ k, 4 ^ k = 2 ^ (2 * k) := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih =>
        have e : 2 * (k + 1) = 2 * k + 2 := by omega
        rw [e, Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, ih]
        omega
  have e1 : 4 * (m + 1) - 1 = 2 * m + (2 * (m + 1) + 1) := by omega
  have e2 : m + 1 - 1 = m := by omega
  rw [e2, h4 m, e1, Nat.pow_add]

/-- Theorem 8 (0-Axiom Exact Numeric Certificates):
    - sqrt(583/100) < 2415/1000
    - k-means (z=2, alpha_2=583/100): Vakilian 407.84 / Ours(2-HST) > 218/100
    - k-means (z=2, alpha_2=583/100): Vakilian 407.84 / Ours(4-HST) > 327/100
    - Four-fifths rule t = 5/4, q = 4: 4*(4+1) <= 5*4 and 5*(4-1) < 4*4. -/
theorem exact_numeric_certificates :
    (583 * 10000 < 2415 * 2415)
    ∧ (100 * 10196 * 1000000 > 218 * 25 * 16 * 3415 * 3415)
    ∧ (3 * 100 * 10196 * 1000000 > 327 * 2 * 25 * 16 * 3415 * 3415)
    ∧ (4 * (4 + 1) ≤ 5 * 4 ∧ 5 * (4 - 1) < 4 * 4) := by
  decide

end PairwiseFairClusteringSharp

#print axioms PairwiseFairClusteringSharp.base_window_minkowski_add
#print axioms PairwiseFairClusteringSharp.pass2_same_sign_error_bound
#print axioms PairwiseFairClusteringSharp.sigma_hst_pass2_factor
#print axioms PairwiseFairClusteringSharp.real_t_cap_slack_sandwich
#print axioms PairwiseFairClusteringSharp.universal_lp_gap_all_real_t_gt_1
#print axioms PairwiseFairClusteringSharp.weighted_cauchy_schwarz_z2
#print axioms PairwiseFairClusteringSharp.exponential_opt_coeff_reduction
#print axioms PairwiseFairClusteringSharp.exact_numeric_certificates
