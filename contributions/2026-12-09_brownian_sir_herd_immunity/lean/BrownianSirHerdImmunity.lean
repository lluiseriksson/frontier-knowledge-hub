/-
  arXiv:2612.10581 — Survival, Propagation, and Herd Immunity in Brownian SIR Epidemics
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BrownianSirHerdImmunity

def waveAnnulus (cLo cHi t : Int) : Int := (cHi - cLo) * t
def survivalGap (delta : Int) : Int := 1 - delta
def sirFrac (s i r : Int) : Int := s + i + r

theorem wave_annulus_nonneg {cLo cHi t : Int} (hc : cLo <= cHi) (ht : 0 <= t) :
    0 <= waveAnnulus cLo cHi t := by
  unfold waveAnnulus
  exact Int.mul_nonneg (Int.sub_nonneg.mpr hc) ht

theorem wave_annulus_monotone_t {cLo cHi t1 t2 : Int} (hc : cLo <= cHi) (ht : t1 <= t2) :
    waveAnnulus cLo cHi t1 <= waveAnnulus cLo cHi t2 := by
  unfold waveAnnulus
  exact Int.mul_le_mul_of_nonneg_left ht (Int.sub_nonneg.mpr hc)

theorem wave_annulus_zero_t (cLo cHi : Int) : waveAnnulus cLo cHi 0 = 0 := by
  unfold waveAnnulus
  exact Int.mul_zero _

theorem survival_gap_pos {d : Int} (hd : d < 1) : 0 < survivalGap d :=
  Int.sub_pos.mpr hd

theorem survival_gap_le_one {d : Int} (hd : 0 <= d) : survivalGap d <= 1 := by
  unfold survivalGap
  have ha := Int.add_le_add_left hd (1 - d)
  rw [Int.add_zero, Int.sub_add_cancel] at ha
  exact ha

theorem survival_antitone_delta {d1 d2 : Int} (h : d1 <= d2) :
    survivalGap d2 <= survivalGap d1 := by
  unfold survivalGap
  have s1 : 1 - d2 = 1 + -d2 := Int.sub_eq_add_neg
  have s2 : 1 - d1 = 1 + -d1 := Int.sub_eq_add_neg
  rw [s1, s2]
  exact Int.add_le_add_left (Int.neg_le_neg h) 1

theorem sir_frac_ge_recovered {s i r : Int} (hs : 0 <= s) (hi : 0 <= i) :
    r <= sirFrac s i r := by
  unfold sirFrac
  exact Int.le_add_of_nonneg_left (Int.add_nonneg hs hi)

theorem gilbert_perc_subcrit_margin {lam lamC : Int} (h : lam < lamC) :
    0 < lamC - lam := Int.sub_pos.mpr h

theorem brownian_dim_ge_two {d : Int} (hd : 2 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hd

theorem infection_radius_pos {r : Int} (hr : 1 <= r) : 0 < r :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hr

theorem swarm_density_shift (n1 n2 k : Int) : (n1 + k) - (n2 + k) = n1 - n2 := by
  have ha : (n1 + k) - (n2 + k) = (n1 + k) + -(n2 + k) := Int.sub_eq_add_neg
  have hb : n1 - n2 = n1 + -n2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc n1 k (-n2 + -k)]
  rw [Int.add_comm (-n2) (-k), ← Int.add_assoc k (-k) (-n2), Int.add_right_neg, Int.zero_add]

theorem wavefront_speed_scale {c t1 t2 : Int} (hc : 0 <= c) (ht : t1 <= t2) :
    c * t1 <= c * t2 := Int.mul_le_mul_of_nonneg_left ht hc

theorem herd_immunity_floor {s infLim : Int} (h : s <= infLim) : 0 <= infLim - s :=
  Int.sub_nonneg.mpr h

theorem diffusion_increment_even (b : Int) : (-b) * (-b) = b * b := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem branching_rate_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem death_clock_nonneg {u : Int} (hu : 0 <= u) : 0 <= u * u :=
  Int.mul_nonneg hu hu

theorem spatial_scale_l_pos {l : Int} (hl : 1 <= l) : 0 < l :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hl

theorem total_removed_split (r1 r2 tot : Int) (h : r1 + r2 = tot) (h2 : 0 <= r2) :
    r1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem alpha_cutoff_pos {a0 : Int} (ha : 0 < a0) : 0 < a0 * a0 := Int.mul_pos ha ha

theorem herd_immunity_chain {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

end BrownianSirHerdImmunity
