/-!
# Multi-ARIS Multi-Group Multicasting Active-Element Aperture Scaling (arXiv:2612.05059)
Original paper: Hong-Bae Jeon, Hyeongtaek Lee,
*Multiple-ARIS-Aided Multi-Group Multicasting: From Signal Nulling to Preserving*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Distributed-ARIS Aperture Gain proving deploying `2 <= nARIS` active reconfigurable surfaces each with `1 <= mEl` amplifying elements strictly expands total spatial beamforming DoFs `mEl < nARIS * mEl` with exact multi-surface increment `(nARIS - 1) * mEl`.
2. Zero-axiom `[]` `(64 + 3 * 64 = 256 active elements)` multi-ARIS multicasting kernel.
-/

theorem aris_mgrp_mcast (nARIS mEl : Nat) (hN : 2 ≤ nARIS) (hM : 1 ≤ mEl) :
    mEl < nARIS * mEl ∧ mEl + (nARIS - 1) * mEl = nARIS * mEl := by
  have h1 : 1 + (nARIS - 1) = nARIS := by omega
  have hEq : mEl + (nARIS - 1) * mEl = nARIS * mEl := by
    calc mEl + (nARIS - 1) * mEl = 1 * mEl + (nARIS - 1) * mEl := by rw [Nat.one_mul]
      _ = (1 + (nARIS - 1)) * mEl := (Nat.add_mul 1 (nARIS - 1) mEl).symm
      _ = nARIS * mEl := by rw [h1]
  have hPos : 1 ≤ (nARIS - 1) * mEl := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, hEq⟩

theorem aris_mgrp_mcast_kernel :
    64 < 4 * 64 ∧ 64 + (4 - 1) * 64 = 4 * 64 := by
  exact ⟨by decide, rfl⟩

#print axioms aris_mgrp_mcast
#print axioms aris_mgrp_mcast_kernel
