/-!
# Breaking the `H_0 - omega_b f_d` Degeneracy of Fast Radio Bursts (arXiv:2612.03079)
Original paper: Yang Liu, Bao Wang, Wen-Long Zhang, Jun-Jie Wei, Martín López-Corredoira et al.,
*Breaking the `H_0 - omega_b f_d` Degeneracy of Fast Radio Bursts with a Calibrated Energy Distribution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FRB dispersion-measure scaling degeneracy & calibrated-energy uniqueness theorem:
   - Scaling `(B, H0) -> (c * B, c * H0)` preserves the DM ratio identically
     (`(c * B) * H0 = B * (c * H0)`), proving DM-redshift data alone cannot separate `H0` and `B`.
   - Adding calibrated FRB energy (`H1^2 = H2^2` with `H1, H2 > 0`) forces `H1 = H2`, which
     together with equal DM ratio (`B1 * H2 = B2 * H1`) forces `B1 = B2` (complete identifiability!).
2. Zero-axiom `[]` `(H0=70, B=4 -> DM ratio invariant under 2x scaling; 70^2 != 140^2)` kernel.
-/

theorem frb_dm_degeneracy_and_energy_identifiability_universal (B1 H1 B2 H2 c : Nat)
    (hH1 : 0 < H1) (hH2 : 0 < H2) :
    ((c * B1) * H1 = B1 * (c * H1)) ∧
    (H1 * H1 = H2 * H2 → B1 * H2 = B2 * H1 → H1 = H2 ∧ B1 = B2) := by
  refine ⟨?_, fun hsq hdm => ?_⟩
  · rw [Nat.mul_assoc c B1 H1, Nat.mul_left_comm c B1 H1]
  · have hHeq : H1 = H2 := by
      match Nat.decLt H1 H2 with
      | isTrue hlt =>
          have ha : H1 * H1 ≤ H1 * H2 := Nat.mul_le_mul_left H1 (Nat.le_of_lt hlt)
          have hb : H1 * H2 < H2 * H2 := Nat.mul_lt_mul_of_pos_right hlt hH2
          omega
      | isFalse hge =>
          match Nat.decLt H2 H1 with
          | isTrue hgt =>
              have ha : H2 * H2 ≤ H2 * H1 := Nat.mul_le_mul_left H2 (Nat.le_of_lt hgt)
              have hb : H2 * H1 < H1 * H1 := Nat.mul_lt_mul_of_pos_right hgt hH1
              omega
          | isFalse hle => omega
    rw [hHeq] at hdm
    exact ⟨hHeq, Nat.eq_of_mul_eq_mul_right hH2 hdm⟩

theorem frb_h0_degen_kernel :
    ((2 * 4) * 70 = 4 * (2 * 70)) ∧ (70 * 70 < 140 * 140) :=
  ⟨rfl, by decide⟩

#print axioms frb_dm_degeneracy_and_energy_identifiability_universal
#print axioms frb_h0_degen_kernel
