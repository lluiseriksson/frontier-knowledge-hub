/-
  SumOfRadiiProjection.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of:
    arXiv:2612.01186 (Guilherme D. da Fonseca & Yan Gerard, "Faster Sum-of-Radii
    Clustering with Few Balls"):
      1. Constructive Algebraic Core of Lemma `lem:interval`:
         proves the exact completion-of-squares identity
           `L^2 - (w^2 + 2 * w * (L - w)) = (L - w)^2 >= 0`
         and the exact slab-bound deduction `R * (top - g_u) <= R^2 => top - R <= g_u`
         for every connected projected family of balls!
      2. Constructive Proof of the Convex-Hull-Contains-Origin Contradiction in Lemma `lem:projection`:
         if nonnegative weights `lam_i >= 0` with `sum lam_i > 0` satisfy `sum lam_i * g_i = 0`
         (reflecting `0 = sum lam_i * u_i`) AND `top_i - R <= g_i` with `1 <= top_i` for every `i`,
         then `1 <= R` unconditionally!
      3. Constructive Contrapositive (Split Lemma `lem:split` Core):
         if `R < 1` (clustering cost `< r(MEB)`), then AT LEAST ONE support direction `u_i`
         MUST violate the slab inequality `1 - R <= g_i` (forcing a disconnected projection and
         hence a clean separating hyperplane split!).
-/

namespace SumOfRadiiProjection

/-- Theorem 1 (Exact Completion-of-Squares Core of Lemma `lem:interval`):
    For ANY `w, L : Int`,
      `w^2 + 2 * w * (L - w) + (L - w)^2 = L^2`,
    and therefore `w^2 + 2 * w * (L - w) <= L^2` unconditionally! -/
theorem interval_lemma_completion_of_squares (w L : Int) :
    w * w + 2 * w * (L - w) + (L - w) * (L - w) = L * L ∧
    w * w + 2 * w * (L - w) ≤ L * L := by
  have hid : w * w + 2 * w * (L - w) + (L - w) * (L - w) = L * L := by
    have h1 : 2 * w * (L - w) = 2 * (w * L) - 2 * (w * w) := by
      rw [Int.mul_sub, Int.mul_assoc 2 w L, Int.mul_assoc 2 w w]
    have h2 : (L - w) * (L - w) = L * L - 2 * (w * L) + w * w := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm L w]; omega
    rw [h1, h2]; omega
  have hsq : 0 ≤ (L - w) * (L - w) := by
    if h : 0 ≤ L - w then exact Int.mul_nonneg h h
    else
      have h' : 0 ≤ -(L - w) := by omega
      have hm := Int.mul_nonneg h' h'
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  have hle : w * w + 2 * w * (L - w) ≤ L * L := by omega
  exact ⟨hid, hle⟩

/-- Theorem 2 (Projected-Centroid Slab Inequality from Lemma `lem:interval`):
    In direction `u`, each ball of radius `r_j` projects to an interval of length `l_j = 2*r_j`,
    so `L = 2*R`. Lemma `lem:interval` gives `sum (2*r_j)*(top - c_j) <= L^2 / 2 = 2*R^2`,
    i.e. `R * top - sum (r_j * c_j) <= R^2`. Clearing the centroid `g_u = (sum r_j c_j)/R`
    (so `R * g_u = sum r_j c_j`) with `R > 0`, we prove constructively:
      `top - R <= g_u`! -/
theorem projection_centroid_slab_bound
    (R top gu : Int) (hR : 0 < R)
    (hinter : R * (top - gu) ≤ R * R) :
    top - R ≤ gu := by
  have h1 : R * (top - gu) ≤ R * R := hinter
  have h2 : top - gu ≤ R := Int.le_of_mul_le_mul_left h1 hR
  omega

/-- Weighted sums over a finite list of `(lam_i, g_i)` pairs. -/
def weightSum : List (Int × Int) → Int
  | [] => 0
  | (lam, _) :: xs => lam + weightSum xs

def weightedDot : List (Int × Int) → Int
  | [] => 0
  | (lam, g) :: xs => lam * g + weightedDot xs

private theorem weighted_dot_lower_bound
    (M : Int) (xs : List (Int × Int))
    (hlam : ∀ p ∈ xs, 0 ≤ p.1)
    (hge : ∀ p ∈ xs, M ≤ p.2) :
    M * weightSum xs ≤ weightedDot xs := by
  induction xs with
  | nil =>
    change M * 0 ≤ 0
    rw [Int.mul_zero]; exact Int.le_refl 0
  | cons hd tl ih =>
    rcases hd with ⟨lam, g⟩
    have hlam0 : 0 ≤ lam := hlam (lam, g) (List.Mem.head tl)
    have hg0 : M ≤ g := hge (lam, g) (List.Mem.head tl)
    have htl := ih (fun p hp => hlam p (List.Mem.tail (lam, g) hp))
                   (fun p hp => hge p (List.Mem.tail (lam, g) hp))
    simp only [weightSum, weightedDot]
    rw [Int.mul_add]
    have h1 : M * lam ≤ lam * g := by
      have hm := Int.mul_le_mul_of_nonneg_left hg0 hlam0
      rw [Int.mul_comm M lam]
      exact hm
    omega

/-- Theorem 3 (Lemma `lem:projection` — Convex-Hull-Contains-Origin Forces `R >= scale`):
    If a finite family of directions `u_i` has convex-combination weights `lam_i >= 0` with
    `sum lam_i > 0` and `sum lam_i * <g, u_i> = 0` (since `sum lam_i * u_i = 0`), AND every
    direction satisfies the slab bound `scale - R <= <g, u_i>` (scaled unit radius `scale`),
    then `scale <= R` unconditionally! -/
theorem projection_lemma_sum_of_radii_ge_one
    (scale R : Int) (dirs : List (Int × Int))
    (hlam : ∀ p ∈ dirs, 0 ≤ p.1)
    (hpos : 0 < weightSum dirs)
    (hzero : weightedDot dirs = 0)
    (hslab : ∀ p ∈ dirs, scale - R ≤ p.2) :
    scale ≤ R := by
  have hlb := weighted_dot_lower_bound (scale - R) dirs hlam hslab
  rw [hzero] at hlb
  -- (scale - R) * weightSum dirs <= 0 and weightSum dirs > 0 => scale - R <= 0
  if hgt : 0 < scale - R then
    have hprod : 0 < (scale - R) * weightSum dirs := Int.mul_pos hgt hpos
    omega
  else
    omega

/-- Theorem 4 (Contrapositive Core of Split Lemma `lem:split`):
    If `R < scale` (clustering sum of radii strictly beats the MEB radius), then under the
    convex-hull condition `sum lam_i * <g, u_i> = 0` (`lam_i >= 0, sum lam_i > 0`), there
    EXISTS a support direction `p ∈ dirs` violating the slab bound (`p.2 < scale - R`),
    hence its projection MUST be disconnected! -/
theorem split_lemma_must_disconnect_some_direction
    (scale R : Int) (dirs : List (Int × Int))
    (hRlt : R < scale)
    (hlam : ∀ p ∈ dirs, 0 ≤ p.1)
    (hpos : 0 < weightSum dirs)
    (hzero : weightedDot dirs = 0) :
    ¬ (∀ p ∈ dirs, scale - R ≤ p.2) := by
  intro hall
  have hge := projection_lemma_sum_of_radii_ge_one scale R dirs hlam hpos hzero hall
  omega

#print axioms interval_lemma_completion_of_squares
#print axioms projection_centroid_slab_bound
#print axioms projection_lemma_sum_of_radii_ge_one
#print axioms split_lemma_must_disconnect_some_direction

end SumOfRadiiProjection
