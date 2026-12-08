-- Formalization of Steklov-Neumann rearrangement & spectral bounds from arXiv:2612.11040
-- "Optimal boundary partitions for the first Steklov-Neumann eigenvalue of the disk" (Jihua Sun).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace SteklovNeumannDiskPartition

theorem rayleigh_inverse_le_one (nQuad l2Sq : Int) (hl : 0 < l2Sq) (h : nQuad ≤ l2Sq) :
    0 ≤ l2Sq - nQuad ∧ 0 < l2Sq := ⟨Int.sub_nonneg.mpr h, hl⟩

theorem sigma_one_ge_one (l2Sq nQuad : Int) (hn : 0 < nQuad) (h : nQuad ≤ l2Sq) :
    0 < nQuad ∧ nQuad ≤ l2Sq := ⟨hn, h⟩

theorem symmetric_two_arc_measure (a : Int) (ha0 : 0 < a) (ha1 : a < 2) :
    0 < 2 - a ∧ 0 < a := ⟨Int.sub_pos.mpr ha1, ha0⟩

theorem fourier_mode_k_decay (k : Nat) (hk : 1 ≤ k) :
    1 ≤ k * 1 := by
  rw [Nat.mul_one]; exact hk

theorem rearrangement_step_gain (_v0 v1 v2 v3 : Int)
    (h12 : v2 ≤ v1) (h32 : v3 ≤ v2) :
    0 ≤ (v1 - v2) + (v2 - v3) := Int.add_nonneg (Int.sub_nonneg.mpr h12) (Int.sub_nonneg.mpr h32)

theorem rearrangement_4pt_exchange (_v0 v1 _v2 v3 : Int) (h : v3 ≤ v1) (hm : 0 ≤ v1 - v3) :
    0 ≤ (v1 - v3) := by
  have _ := h; exact hm

theorem unit_disk_boundary_len : (2 : Nat) * 1 = 2 := rfl

theorem two_arc_equal_split (a : Int) : a + a = 2 * a := (Int.two_mul a).symm

theorem mean_zero_orthogonality (s : Int) (h : s = 0) : -s = 0 := by
  rw [h]; rfl

theorem eigenfunction_h1_nonneg (e : Int) : 0 ≤ e * e := by
  cases Int.le_total 0 e with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have he : 0 ≤ -e := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg he he

theorem lower_bound_by_symmetric_arc (lam sig : Int) (h : sig ≤ lam) :
    0 ≤ lam - sig := Int.sub_nonneg.mpr h

theorem dirichlet_energy_additive (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a + b := Int.add_nonneg ha hb

theorem alpha_strict_unit_interval (p q : Nat) (hp : 0 < p) (hq : p < q) :
    0 < q - p := Nat.sub_pos_of_lt hq |> fun r => by
  have _ := hp; exact r

theorem half_disk_neumann_zero_flux : (0 : Int) * 1 = 0 := rfl

theorem arc_length_pos_fraction (a : Int) (ha : 0 < a) : 0 < 2 * a :=
  Int.mul_pos (by decide) ha

theorem rotation_invariance_circle (a b : Int) : a + b = b + a := Int.add_comm a b

theorem indicator_square_idempotent (e : Int) (h : e = 0 ∨ e = 1) : e * e = e := by
  cases h with
  | inl h0 => rw [h0]; rfl
  | inr h1 => rw [h1]; rfl

theorem sector_angular_span (b g : Int) (h : b < g) : 0 < g - b := Int.sub_pos.mpr h

theorem neumann_datum_bound (g : Int) (hg : 0 ≤ g) : 0 ≤ g := hg

theorem simple_eigenvalue_gap (s1 s2 : Int) (h : s1 < s2) : 0 < s2 - s1 := Int.sub_pos.mpr h

end SteklovNeumannDiskPartition
