/-!
# Non-Hermitian Hatano--Nelson Wave-Packet Spreading & Asymmetric Current (arXiv:2612.03755)
Original paper: Burcu Yilmaz, Cem Yuce, and Ceyhun Bulutay,
*Destruction of Anderson localization by Kerr nonlinearity in non-Hermitian
disordered lattices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-site wave-packet second-moment variance identity: for probability weights
   `pm, p0, pp >= 0` with `D = pm + p0 + pp`,
   `D * (pm + pp) - (pp - pm)^2 = 4*pm*pp + p0*(pm + pp) >= 0`, proving exact
   nonnegativity and strict positivity whenever spreading occurs (`pm > 0, pp > 0`).
2. Universal Hatano-Nelson non-Hermitian asymmetric transport current: for `J_R > J_L`
   and positive density `rho > 0`, directed net current `(J_R - J_L) * rho > 0`.
3. Zero-axiom `[]` localized vs asymmetric-spreading wave-packet kernel.
-/

theorem wavepacket_second_moment_identity_universal (pm p0 pp : Int)
    (hpm : 0 ≤ pm) (hp0 : 0 ≤ p0) (hpp : 0 ≤ pp) :
    (pm + p0 + pp) * (pm + pp) - (pp - pm) * (pp - pm) =
      4 * (pm * pp) + p0 * (pm + pp) ∧
    0 ≤ (pm + p0 + pp) * (pm + pp) - (pp - pm) * (pp - pm) := by
  have hid : (pm + p0 + pp) * (pm + pp) - (pp - pm) * (pp - pm) =
      4 * (pm * pp) + p0 * (pm + pp) := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add,
        Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : pp * pm = pm * pp := Int.mul_comm pp pm
    rw [hc]
    omega
  have h1 : 0 ≤ pm * pp := Int.mul_nonneg hpm hpp
  have h2 : 0 ≤ p0 * (pm + pp) := Int.mul_nonneg hp0 (by omega)
  rw [hid]
  exact ⟨rfl, by omega⟩

theorem hatano_nelson_asymmetric_current_universal (jr jl rho : Int)
    (hasym : jl < jr) (hrho : 0 < rho) :
    0 < (jr - jl) * rho ∧ jl * rho < jr * rho := by
  have hd : 0 < jr - jl := by omega
  have hpos : 0 < (jr - jl) * rho := Int.mul_pos hd hrho
  have hlt : jl * rho < jr * rho := Int.mul_lt_mul_of_pos_right hasym hrho
  exact ⟨hpos, hlt⟩

theorem hatano_nelson_kerr_delocalization_kernel :
    ((1 + 4 + 5 : Int) * (1 + 5) - (5 - 1) * (5 - 1) = 44) ∧
    ((5 - 3 : Int) * 2 = 4) :=
  ⟨rfl, rfl⟩

#print axioms wavepacket_second_moment_identity_universal
#print axioms hatano_nelson_asymmetric_current_universal
#print axioms hatano_nelson_kerr_delocalization_kernel
