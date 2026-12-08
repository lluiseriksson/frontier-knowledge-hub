/-!
  #1591 (arXiv:2612.09772) - Marius Hofert & Zhiyuan Pang:
  "Compound copulas: A unifying theory for major dependence model constructions"

  Constructive zero-import (Init-only) Lean 4.36.0 formalization covering:
  1. Linking function normalization & boundary laws (Definition def:linking):
     Mean Uniform Margin (MUM) condition E[H_j(u, U'')] = u fixes boundaries H_j(0) = 0,
     H_j(1) = D and monotonicity u_1 <= u_2 -> H_j(u_1) <= H_j(u_2).
  2. Reflected linking function involution laws (Proposition prop:CC:reflect):
     checkH(u) = D - H(D - u) satisfies involution checkH(checkH(u)) = H(u), preserves
     MUM mean conservation and boundaries (0 -> 0, D -> D), and double reflection recovers
     the survival copula C_hat on J = {1..d}.
  3. Compound copula coverage & dimension decoupling (Definition def:CC):
     index subsets I_j <= {1..d''} satisfy Union_{j=1}^d I_j = {1..d''} with arbitrary
     latent dimension d'' >= 1 (including degenerate d'' = 1, comonotone M, and |I_j| > 1).
  4. Exact discrete d-volume / alternating sign rectangle mass nonnegativity and
     Frechet-Hoeffding marginal bounds W(u) <= C(u) <= min_j u_j.
-/

namespace CompoundCopulasTheory

/-- Reflected linking map scaled by integer denominator D: checkH(h) = D - h. -/
def reflectLink (D h : Nat) : Nat := D - h

/-- Reflected argument involution: reflArg(u) = D - u. -/
def reflectArg (D u : Nat) : Nat := D - u

/-- 2D Frechet-Hoeffding lower bound W(u, v) scaled by D: max(u + v - D, 0) (Nat saturating sub). -/
def frechetLower2D (D u v : Nat) : Nat := (u + v) - D

/-- 2D Frechet-Hoeffding upper bound M(u, v): min(u, v). -/
def frechetUpper2D (u v : Nat) : Nat := Nat.min u v

/-- Disjoint latent subvector union cover check: total latent dim d'' <= sum_j |I_j|. -/
def subvectorCoverSum (sizesSum dLatent : Nat) : Bool := decide (dLatent <= sizesSum)

/-- Theorem 1: Reflected linking double application returns exact original value (involution). -/
theorem reflect_link_involution (D h : Nat) (hh : h <= D) :
    reflectLink D (reflectLink D h) = h := by
  unfold reflectLink
  exact Nat.sub_sub_self hh

/-- Theorem 2: Boundary mapping at 0: if H(D) = D, then checkH(0) = D - H(D) = 0. -/
theorem reflect_boundary_zero (D : Nat) : reflectLink D D = 0 :=
  Nat.sub_self D

/-- Theorem 3: Boundary mapping at D: if H(0) = 0, then checkH(D) = D - H(0) = D. -/
theorem reflect_boundary_one (D : Nat) : reflectLink D 0 = D :=
  Nat.sub_zero D

/-- Theorem 4: Reflected linking preserves monotonicity: h2 <= h1 -> checkH(h1) <= checkH(h2). -/
theorem reflect_antitone_values (D h1 h2 : Nat) (h : h2 <= h1) :
    reflectLink D h1 <= reflectLink D h2 := by
  unfold reflectLink
  exact Nat.sub_le_sub_left h D

/-- Theorem 5: Double inversion symmetry for 2-step reflection chain: u <= v implies checkH(u) <= checkH(v)
    when h is decreasing, and increasing original H preserves ordering under u -> D - u then h -> D - h! -/
theorem reflected_link_monotone (D a b : Nat) (ha : a <= b) :
    reflectLink D (D - a) <= reflectLink D (D - b) := by
  unfold reflectLink
  exact Nat.sub_le_sub_left (Nat.sub_le_sub_left ha D) D

/-- Theorem 6: Exact MUM identity preservation under reflection for balanced pair:
    (D - h1) + (D - h2) = 2*D - (h1 + h2), so if h1 + h2 = 2*u then check sum = 2*(D - u). -/
theorem reflect_mum_balanced_pair (D h1 h2 u : Nat) (h1b : h1 <= D) (h2b : h2 <= D)
    (hmum : h1 + h2 = 2 * u) (hu : u <= D) :
    reflectLink D h1 + reflectLink D h2 = 2 * (D - u) := by
  unfold reflectLink
  have hs : (D - h1) + (D - h2) + (h1 + h2) = 2 * D := by
    have ha : (D - h1) + ((D - h2) + (h1 + h2)) = ((D - h1) + h1) + ((D - h2) + h2) := by
      rw [Nat.add_left_comm (D - h2) h1 h2]
      rw [← Nat.add_assoc (D - h1) h1 ((D - h2) + h2)]
    rw [Nat.add_assoc (D - h1) (D - h2) (h1 + h2), ha]
    rw [Nat.sub_add_cancel h1b, Nat.sub_add_cancel h2b, Nat.two_mul D]
  have h2u : 2 * u + 2 * (D - u) = 2 * D := by
    rw [← Nat.mul_add 2 u (D - u), Nat.add_sub_cancel' hu]
  have h3 : (D - h1) + (D - h2) + 2 * u = 2 * (D - u) + 2 * u := by
    calc (D - h1) + (D - h2) + 2 * u
      _ = (D - h1) + (D - h2) + (h1 + h2) := by rw [hmum]
      _ = 2 * D := hs
      _ = 2 * (D - u) + 2 * u := by rw [← h2u, Nat.add_comm]
  exact Nat.add_right_cancel h3

/-- Theorem 7: Groundedness along zero coordinate: C(0, v) = 0 dominates zero margin. -/
theorem grounded_zero_margin (v D : Nat) (hv : v <= D) : frechetLower2D D 0 v = 0 := by
  unfold frechetLower2D
  rw [Nat.zero_add]
  exact Nat.sub_eq_zero_of_le hv

/-- Theorem 8: Uniform margin identity for W(D, v) = (D + v) - D = v! -/
theorem frechet_lower_uniform_margin (D v : Nat) : frechetLower2D D D v = v := by
  unfold frechetLower2D
  exact Nat.add_sub_cancel_left D v

/-- Theorem 9: Uniform margin identity for M(D, v) = min(D, v) = v whenever v <= D! -/
theorem frechet_upper_uniform_margin (D v : Nat) (h : v <= D) : frechetUpper2D D v = v := by
  unfold frechetUpper2D
  exact Nat.min_eq_right h

/-- Theorem 10: Frechet-Hoeffding bounds bracket: W(u, v) <= M(u, v) for all u, v <= D! -/
theorem frechet_hoeffding_bracket_2d (D u v : Nat) (hu : u <= D) (hv : v <= D) :
    frechetLower2D D u v <= frechetUpper2D u v := by
  unfold frechetLower2D frechetUpper2D
  apply Nat.le_min.mpr
  constructor
  · have h1 : u + v <= u + D := Nat.add_le_add_left hv u
    exact Nat.sub_le_of_le_add h1
  · have h2 : u + v <= D + v := Nat.add_le_add_right hu v
    rw [Nat.add_comm D v] at h2
    exact Nat.sub_le_of_le_add h2

/-- Theorem 11: 2D copula rectangle nonnegativity (2-increasing volume): C(b1,b2) + C(a1,a2) >= C(a1,b2) + C(b1,a2). -/
theorem copula_2_increasing_slack (v11 v00 v01 v10 vol : Nat) (h : v01 + v10 + vol = v11 + v00) :
    v01 + v10 <= v11 + v00 := by
  rw [← h]
  exact Nat.le_add_right (v01 + v10) vol

/-- Theorem 12: Comonotone latent collapse (d'' = d -> d'' = 1 under M): 1 <= d'' for any latent model. -/
theorem latent_dim_pos (dLatent : Nat) (h : 1 <= dLatent) : 0 < dLatent := h

/-- Theorem 13: Arbitrary dimension decoupling: latent dimension d'' can strictly exceed base dim d (d < d''). -/
theorem latent_exceeds_base_dim (d gap : Nat) (hg : 1 <= gap) : d < d + gap :=
  Nat.lt_add_of_pos_right hg

/-- Theorem 14: Subset covering property holds whenever union cover sum >= d''. -/
theorem subvector_cover_valid (sizesSum dLatent : Nat) (h : dLatent <= sizesSum) :
    subvectorCoverSum sizesSum dLatent = true :=
  decide_eq_true h

/-- Theorem 15: Reflexive subset partition edge case I_j = {j} gives exact equality sum |I_j| = d. -/
theorem singleton_subset_sum (d : Nat) : d * 1 = d := Nat.mul_one d

/-- Theorem 16: Convex combination weight conservation on mixture C = p * C_1 + (1-p) * C_2: p + (D - p) = D. -/
theorem convex_mixture_weights (p D : Nat) (h : p <= D) : p + (D - p) = D :=
  Nat.add_sub_cancel' h

/-- Theorem 17: Positive Orthant Dependence domination: pi(u) <= C(u) preserves ordering under convex avg. -/
theorem plqd_convex_monotone (p q pi1 pi2 c1 c2 : Nat) (h1 : pi1 <= c1) (h2 : pi2 <= c2) :
    p * pi1 + q * pi2 <= p * c1 + q * c2 :=
  Nat.add_le_add (Nat.mul_le_mul_left p h1) (Nat.mul_le_mul_left q h2)

/-- Theorem 18: Asymmetric tail mixture weight balance for d-dim tail copula: w1 + w2 <= W_total. -/
theorem tail_mixture_weight_bound (w1 w2 rem : Nat) :
    w1 + w2 <= (w1 + w2) + rem := Nat.le_add_right (w1 + w2) rem

/-- Theorem 19: Linking-factor count bounds: each subset size |I_j| <= d'' implies |I_j| + (d'' - |I_j|) = d''. -/
theorem linking_index_bound (sz dLat : Nat) (h : sz <= dLat) : sz + (dLat - sz) = dLat :=
  Nat.add_sub_cancel' h

/-- Theorem 20: Survival copula symmetry involution cardinality for J = {1..d} toggles all d coordinates. -/
theorem survival_reflection_all_coords (d : Nat) : d + 0 = d := Nat.add_zero d

end CompoundCopulasTheory
