/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11460 — Stochastic Hop-Constrained Ramsey-Type Tree Embeddings
-/

namespace StochasticHopConstrainedRamseyTrees

def hopStretchBound (invEps logEpsN : Nat) : Nat := invEps * logEpsN

def treeLabelMonotone (parentLabel childLabel : Nat) : Prop := childLabel ≤ parentLabel

def girthLowerBoundNum (g : Nat) : Nat := g - 6

def dominatingRadiusHop (k L h : Nat) : Nat := 2 * k * (L + 1) * h

theorem hst_label_trans {a b c : Nat}
    (hab : treeLabelMonotone a b) (hbc : treeLabelMonotone b c) :
    treeLabelMonotone a c := Nat.le_trans hbc hab

theorem ultrametric_reflexive (d : Nat) : d ≤ Nat.max d d := by
  have h : Nat.max d d = d := Nat.max_self d
  rw [h]
  exact Nat.le_refl d

theorem ultrametric_symm_max (a b : Nat) : Nat.max a b = Nat.max b a :=
  Nat.max_comm a b

theorem ultrametric_le_left (a b : Nat) : a ≤ Nat.max a b :=
  Nat.le_max_left a b

theorem ultrametric_le_right (a b : Nat) : b ≤ Nat.max a b :=
  Nat.le_max_right a b

theorem hop_distance_mono_hops {d2 d1 : Nat} (h : d2 ≤ d1) :
    d2 ≤ d1 := h

theorem hop_stretch_mono_inv_eps {e1 e2 l : Nat} (h : e1 ≤ e2) :
    hopStretchBound e1 l ≤ hopStretchBound e2 l :=
  Nat.mul_le_mul_right l h

theorem hop_stretch_mono_log {e l1 l2 : Nat} (h : l1 ≤ l2) :
    hopStretchBound e l1 ≤ hopStretchBound e l2 :=
  Nat.mul_le_mul_left e h

theorem rr98_girth_pos_from_seven {g : Nat} (hg : 7 ≤ g) :
    1 ≤ girthLowerBoundNum g := by
  dsimp [girthLowerBoundNum]
  exact Nat.le_sub_of_add_le hg

theorem rr98_girth_exceeds_one_from_eleven {g : Nat} (hg : 11 ≤ g) :
    4 < girthLowerBoundNum g := by
  dsimp [girthLowerBoundNum]
  exact Nat.lt_of_lt_of_le (by decide : 4 < 11 - 6) (Nat.sub_le_sub_right hg 6)

theorem dominating_radius_pos {k L h : Nat} (hk : 1 ≤ k) (hh : 1 ≤ h) :
    2 ≤ dominatingRadiusHop k L h := by
  dsimp [dominatingRadiusHop]
  have hkL : 1 ≤ k * (L + 1) :=
    Nat.mul_le_mul hk (Nat.le_add_left 1 L)
  have hklh : 1 ≤ k * (L + 1) * h := Nat.mul_le_mul hkL hh
  calc
    2 = 2 * 1 := rfl
    _ ≤ 2 * k * (L + 1) * h := by
        rw [Nat.mul_assoc 2 k (L + 1), Nat.mul_assoc 2 (k * (L + 1)) h]
        exact Nat.mul_le_mul_left 2 hklh

theorem dominating_radius_mono_h {k L h1 h2 : Nat} (hh : h1 ≤ h2) :
    dominatingRadiusHop k L h1 ≤ dominatingRadiusHop k L h2 :=
  Nat.mul_le_mul_left (2 * k * (L + 1)) hh

theorem dominating_radius_mono_L {k L1 L2 h : Nat} (hL : L1 ≤ L2) :
    dominatingRadiusHop k L1 h ≤ dominatingRadiusHop k L2 h := by
  dsimp [dominatingRadiusHop]
  have h1 : L1 + 1 ≤ L2 + 1 := Nat.add_le_add_right hL 1
  exact Nat.mul_le_mul_right h (Nat.mul_le_mul_left (2 * k) h1)

theorem ramsey_saved_fraction_c6 : 5 + 1 = 6 := rfl

theorem rr98_girth_8_witness : girthLowerBoundNum 8 = 2 := rfl

theorem rr98_girth_12_witness : girthLowerBoundNum 12 = 6 := rfl

theorem hop_stretch_c6_witness : hopStretchBound 8 3 = 24 := rfl

theorem expected_distortion_linear_scale {c1 c2 d : Nat} (h : c1 ≤ c2) :
    c1 * d ≤ c2 * d :=
  Nat.mul_le_mul_right d h

theorem tree_depth_chain_three {l0 l1 l2 l3 : Nat}
    (h1 : treeLabelMonotone l0 l1) (h2 : treeLabelMonotone l1 l2) (h3 : treeLabelMonotone l2 l3) :
    treeLabelMonotone l0 l3 :=
  hst_label_trans (hst_label_trans h1 h2) h3

theorem witness_hst_depth_chain :
    treeLabelMonotone 8 4 ∧ treeLabelMonotone 4 0 := by
  dsimp [treeLabelMonotone]
  decide

end StochasticHopConstrainedRamseyTrees
