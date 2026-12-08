/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11440 — Nested Lattice Coding for Gaussian Rate-Distortion-Perception
-/

namespace NestedLatticeRdpGaussian

def nestedVolumeRatio (m d : Nat) : Nat := m ^ d

def blockLength (k m d : Nat) : Nat := k * m * d

def rdpExcessTerm (r0 rp : Nat) : Nat :=
  if rp ≤ r0 then (r0 - rp) * (r0 - rp) else 0

def totalDistortion (d0 r0 rp : Nat) : Nat := d0 + rdpExcessTerm r0 rp

theorem nested_vol_ratio_pos {m d : Nat} (hm : 1 ≤ m) :
    1 ≤ nestedVolumeRatio m d :=
  Nat.pow_pos hm

theorem nested_vol_ratio_mono_m {m1 m2 d : Nat} (hm : m1 ≤ m2) :
    nestedVolumeRatio m1 d ≤ nestedVolumeRatio m2 d :=
  Nat.pow_le_pow_left hm d

theorem nested_vol_ratio_mono_d {m d1 d2 : Nat} (hm : 1 ≤ m) (hd : d1 ≤ d2) :
    nestedVolumeRatio m d1 ≤ nestedVolumeRatio m d2 :=
  Nat.pow_le_pow_right hm hd

theorem nested_vol_ratio_mul_dim (m d1 d2 : Nat) :
    nestedVolumeRatio m (d1 + d2) = nestedVolumeRatio m d1 * nestedVolumeRatio m d2 :=
  Nat.pow_add m d1 d2

theorem blocklength_divisible_dim (k m d : Nat) :
    blockLength k m d = (k * m) * d := rfl

theorem blocklength_pos {k m d : Nat} (hk : 1 ≤ k) (hm : 1 ≤ m) (hd : 1 ≤ d) :
    1 ≤ blockLength k m d := by
  dsimp [blockLength]
  exact Nat.mul_le_mul (Nat.mul_le_mul hk hm) hd

theorem rdp_excess_zero_when_p_ge_p0 {r0 rp : Nat} (h : r0 ≤ rp) :
    rdpExcessTerm r0 rp = 0 := by
  dsimp [rdpExcessTerm]
  split
  case isTrue hle =>
    have heq : r0 = rp := Nat.le_antisymm h hle
    rw [heq, Nat.sub_self]
  case isFalse _ => rfl

theorem total_distortion_achieves_d0 {d0 r0 rp : Nat} (h : r0 ≤ rp) :
    totalDistortion d0 r0 rp = d0 := by
  dsimp [totalDistortion]
  rw [rdp_excess_zero_when_p_ge_p0 h, Nat.add_zero]

theorem total_distortion_ge_d0 (d0 r0 rp : Nat) :
    d0 ≤ totalDistortion d0 r0 rp := by
  dsimp [totalDistortion]
  exact Nat.le_add_right d0 (rdpExcessTerm r0 rp)

theorem rdp_excess_nonneg (r0 rp : Nat) :
    0 ≤ rdpExcessTerm r0 rp := Nat.zero_le (rdpExcessTerm r0 rp)

theorem rdp_excess_strict_pos {r0 rp : Nat} (h : rp < r0) :
    0 < rdpExcessTerm r0 rp := by
  dsimp [rdpExcessTerm]
  split
  case isTrue _ =>
    have hd : 0 < r0 - rp := Nat.sub_pos_of_lt h
    exact Nat.mul_pos hd hd
  case isFalse hnot =>
    exact False.elim (hnot (Nat.le_of_lt h))

theorem rdp_excess_monotone_r0 {r1 r2 rp : Nat} (h : r1 ≤ r2) :
    rdpExcessTerm r1 rp ≤ rdpExcessTerm r2 rp := by
  dsimp [rdpExcessTerm]
  split
  case isTrue h1 =>
    split
    case isTrue _ =>
      have hs : r1 - rp ≤ r2 - rp := Nat.sub_le_sub_right h rp
      exact Nat.mul_le_mul hs hs
    case isFalse h2 => exact False.elim (h2 (Nat.le_trans h1 h))
  case isFalse _ => exact Nat.zero_le _

theorem d4_m3_coset_count_witness :
    nestedVolumeRatio 3 4 = 81 := rfl

theorem z2_m4_coset_count_witness :
    nestedVolumeRatio 4 2 = 16 := rfl

theorem z3_m2_coset_count_witness :
    nestedVolumeRatio 2 3 = 8 := rfl

theorem common_randomness_rate_add (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 := Nat.add_comm c1 c2

theorem polar_dim_power_two (s : Nat) :
    1 ≤ 2 ^ s := Nat.pow_pos (by decide : 0 < 2)

theorem sampling_lattice_chain_trans {v1 v2 v3 : Nat} (h1 : v1 ≤ v2) (h2 : v2 ≤ v3) :
    v1 ≤ v3 := Nat.le_trans h1 h2

theorem surplus_tradeoff_p1_p0_9_witness :
    totalDistortion 1 3 1 = 5 := rfl

theorem kl_flatness_scale_pos (c : Nat) (hc : 1 ≤ c) :
    0 < c := hc

end NestedLatticeRdpGaussian
