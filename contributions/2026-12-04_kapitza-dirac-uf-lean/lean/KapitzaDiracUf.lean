/-!
# Ultrafast Kapitza-Dirac Quantized 2n*hbar*k Momentum Transfer (arXiv:2612.05949)
Original paper: Tobias Heldt, Hao Liang, Lennart Guth, Jan-Hendrik Oelmann, Anant Agarwal, Lukas Matt, Karen Z. Hatsagortsyan, Christoph H. Keitel, Thomas Pfeifer, José R. Crespo López-Urrutia,
*Resolving the ultrafast Kapitza-Dirac effect beyond the focusing threshold*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Standing-Wave Recoil Parity proving `n`-th order Kapitza-Dirac diffraction recoil `2 * n * kLat` for `1 <= n, kLat` is always an even multiple of photon momentum `(2 * n * kLat) % 2 = 0` and exceeds single-order recoil `2 * kLat <= 2 * n * kLat`.
2. Zero-axiom `[]` `(2 * 3 * 4 = 24, even)` Kapitza-Dirac kernel.
-/

theorem kapitza_dirac_uf (n kLat : Nat) (hN : 1 ≤ n) :
    (2 * n * kLat) % 2 = 0 ∧ 2 * kLat ≤ 2 * n * kLat := by
  refine ⟨?_, ?_⟩
  · have hEq : 2 * n * kLat = 2 * (n * kLat) := Nat.mul_assoc 2 n kLat
    rw [hEq]
    omega
  · calc 2 * kLat = 2 * 1 * kLat := by simp
      _ ≤ 2 * n * kLat := Nat.mul_le_mul_right kLat (Nat.mul_le_mul_left 2 hN)

theorem kapitza_dirac_uf_kernel :
    (2 * 3 * 4) % 2 = 0 ∧ 2 * 4 ≤ 2 * 3 * 4 := by
  exact ⟨rfl, by decide⟩

#print axioms kapitza_dirac_uf
#print axioms kapitza_dirac_uf_kernel
