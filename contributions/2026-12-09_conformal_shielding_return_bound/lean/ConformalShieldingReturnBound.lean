/-
  arXiv:2612.10763 — Online Conformal Shielding Return Bounds & Score Clamping Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ConformalShieldingReturnBound

def discTerm (g r : Int) : Int := g * r
def epReturn3 (g1 g2 g3 r1 r2 r3 : Int) : Int := g1 * r1 + g2 * r2 + g3 * r3
def safetyClamp (s x : Int) : Int := min s (max 0 x)
def bellmanNum (c g v ter : Int) : Int := c + g * ((1 - ter) * v)

theorem disc_term_nonneg {g r : Int} (hg : 0 <= g) (hr : 0 <= r) : 0 <= discTerm g r :=
  Int.mul_nonneg hg hr

theorem disc_term_le_rmax {g r rMax s : Int}
    (hg0 : 0 <= g) (hgs : g <= s) (hr0 : 0 <= r) (hrm : r <= rMax) :
    discTerm g r <= s * rMax :=
  Int.mul_le_mul hgs hrm hr0 (Int.le_trans hg0 hgs)

theorem ep_return3_nonneg {g1 g2 g3 r1 r2 r3 : Int}
    (hg1 : 0 <= g1) (hg2 : 0 <= g2) (hg3 : 0 <= g3)
    (hr1 : 0 <= r1) (hr2 : 0 <= r2) (hr3 : 0 <= r3) :
    0 <= epReturn3 g1 g2 g3 r1 r2 r3 :=
  Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hg1 hr1) (Int.mul_nonneg hg2 hr2)) (Int.mul_nonneg hg3 hr3)

theorem ep_return3_le_cap {g1 g2 g3 r1 r2 r3 rMax s : Int}
    (hg1 : 0 <= g1) (hs1 : g1 <= s) (hg2 : 0 <= g2) (hs2 : g2 <= s) (hg3 : 0 <= g3) (hs3 : g3 <= s)
    (hr1 : 0 <= r1) (hm1 : r1 <= rMax) (hr2 : 0 <= r2) (hm2 : r2 <= rMax) (hr3 : 0 <= r3) (hm3 : r3 <= rMax) :
    epReturn3 g1 g2 g3 r1 r2 r3 <= 3 * (s * rMax) := by
  unfold epReturn3
  have b1 : g1 * r1 <= s * rMax := disc_term_le_rmax hg1 hs1 hr1 hm1
  have b2 : g2 * r2 <= s * rMax := disc_term_le_rmax hg2 hs2 hr2 hm2
  have b3 : g3 * r3 <= s * rMax := disc_term_le_rmax hg3 hs3 hr3 hm3
  have hsum : g1 * r1 + g2 * r2 + g3 * r3 <= s * rMax + s * rMax + s * rMax :=
    Int.add_le_add (Int.add_le_add b1 b2) b3
  have h3 : (2 : Int) + 1 = 3 := rfl
  rw [← h3, Int.add_mul, Int.two_mul, Int.one_mul]
  exact hsum

theorem ep_return3_zero_reward (g1 g2 g3 : Int) : epReturn3 g1 g2 g3 0 0 0 = 0 := by
  unfold epReturn3
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem ep_return3_monotone_r {g1 g2 g3 r1a r1b r2 r3 : Int} (hg1 : 0 <= g1) (hr : r1a <= r1b) :
    epReturn3 g1 g2 g3 r1a r2 r3 <= epReturn3 g1 g2 g3 r1b r2 r3 := by
  unfold epReturn3
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hr hg1) (g2 * r2)) (g3 * r3)

theorem safety_clamp_le_top (s x : Int) : safetyClamp s x <= s :=
  Int.min_le_left s (max 0 x)

theorem safety_clamp_ge_zero {s : Int} (hs : 0 <= s) (x : Int) : 0 <= safetyClamp s x := by
  unfold safetyClamp
  exact Int.le_min.mpr ⟨hs, Int.le_max_left 0 x⟩

theorem safety_clamp_in_unit {s x : Int} (h0 : 0 <= x) (hs : x <= s) :
    safetyClamp s x = x := by
  unfold safetyClamp
  rw [Int.max_eq_right h0, Int.min_eq_right hs]

theorem safety_clamp_below_zero {s x : Int} (hx : x <= 0) (hs : 0 <= s) :
    safetyClamp s x = 0 := by
  unfold safetyClamp
  rw [Int.max_eq_left hx, Int.min_eq_right hs]

theorem safety_clamp_above_top {s x : Int} (h0 : 0 <= s) (hs : s <= x) :
    safetyClamp s x = s := by
  unfold safetyClamp
  have h0x : 0 <= x := Int.le_trans h0 hs
  rw [Int.max_eq_right h0x, Int.min_eq_left hs]

theorem safety_clamp_monotone {s x1 x2 : Int} (h : x1 <= x2) :
    safetyClamp s x1 <= safetyClamp s x2 := by
  unfold safetyClamp
  have hm : max 0 x1 <= max 0 x2 :=
    Int.max_le.mpr ⟨Int.le_max_left 0 x2, Int.le_trans h (Int.le_max_right 0 x2)⟩
  exact Int.le_min.mpr ⟨Int.min_le_left s (max 0 x1), Int.le_trans (Int.min_le_right s (max 0 x1)) hm⟩

theorem safety_clamp_idempotent {s : Int} (hs : 0 <= s) (x : Int) :
    safetyClamp s (safetyClamp s x) = safetyClamp s x :=
  safety_clamp_in_unit (safety_clamp_ge_zero hs x) (safety_clamp_le_top s x)

theorem safety_clamp_zero_scale (x : Int) : safetyClamp 0 x = 0 :=
  Int.le_antisymm (safety_clamp_le_top 0 x) (safety_clamp_ge_zero (Int.le_refl 0) x)

theorem bellman_num_terminal (c g v : Int) : bellmanNum c g v 1 = c := by
  unfold bellmanNum
  rw [Int.sub_self, Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem bellman_num_continue (c g v : Int) : bellmanNum c g v 0 = c + g * v := by
  unfold bellmanNum
  rw [Int.sub_zero, Int.one_mul]

theorem bellman_num_ge_cost {c g v : Int} (hg : 0 <= g) (hv : 0 <= v) (ht : ter <= 1) :
    c <= bellmanNum c g v ter := by
  unfold bellmanNum
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hg (Int.mul_nonneg (Int.sub_nonneg.mpr ht) hv))

theorem bellman_num_nonneg {c g v ter : Int} (hc : 0 <= c) (hg : 0 <= g) (hv : 0 <= v) (ht : ter <= 1) :
    0 <= bellmanNum c g v ter :=
  Int.le_trans hc (bellman_num_ge_cost hg hv ht)

theorem bellman_num_monotone_v {c g v1 v2 ter : Int} (hg : 0 <= g) (ht : ter <= 1) (hv : v1 <= v2) :
    bellmanNum c g v1 ter <= bellmanNum c g v2 ter := by
  unfold bellmanNum
  have h1 : (1 - ter) * v1 <= (1 - ter) * v2 := Int.mul_le_mul_of_nonneg_left hv (Int.sub_nonneg.mpr ht)
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h1 hg) c

theorem bellman_num_zero_discount (c v ter : Int) : bellmanNum c 0 v ter = c := by
  unfold bellmanNum
  rw [Int.zero_mul, Int.add_zero]

end ConformalShieldingReturnBound
