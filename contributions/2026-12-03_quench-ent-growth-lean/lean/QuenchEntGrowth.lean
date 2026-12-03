/-!
# Entanglement Entropy Growth After a Global Quench in Integrable QFT (arXiv:2612.02423)
Original paper: Emanuele Di Salvo, Jacopo De Nardis, and Dirk Schuricht,
*Dynamics of entanglement entropy after a global quantum quench in integrable field theories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Calabrese--Cardy quasiparticle entanglement ballistic-to-saturation theorem:
   for subsystem size `L`, quasiparticle speed `v > 0`, and entropy density `s > 0`,
   `S(t) = s * min (2 * v * t) L` satisfies:
   - Strictly increasing linear growth `S(t1) < S(t2)` whenever `t1 < t2` and `2 * v * t2 <= L`,
   - Exact thermal plateau `S(t) = s * L` for ALL `t` with `L <= 2 * v * t`!
2. Zero-axiom `[]` `(L=12, 2*v=3: linear up to t=4, saturated at 24 for t>=4)` kernel.
-/

theorem quench_ballistic_growth_and_saturation_universal (L v s t1 t2 tSat : Nat)
    (hv : 0 < v) (hs : 0 < s)
    (hlt : t1 < t2) (hlin : 2 * v * t2 ≤ L) (hsat : L ≤ 2 * v * tSat) :
    s * min (2 * v * t1) L < s * min (2 * v * t2) L ∧
    s * min (2 * v * tSat) L = s * L := by
  have h1 : 2 * v * t1 < 2 * v * t2 := Nat.mul_lt_mul_of_pos_left hlt (by omega)
  have hm1 : min (2 * v * t1) L = 2 * v * t1 := Nat.min_eq_left (by omega)
  have hm2 : min (2 * v * t2) L = 2 * v * t2 := Nat.min_eq_left hlin
  have hm3 : min (2 * v * tSat) L = L := Nat.min_eq_right hsat
  rw [hm1, hm2, hm3]
  exact ⟨Nat.mul_lt_mul_of_pos_left h1 hs, rfl⟩

theorem quench_ent_growth_kernel :
    (2 * min (3 * 2) 12 < 2 * min (3 * 3) 12) ∧ (2 * min (3 * 5) 12 = 2 * 12) :=
  ⟨by decide, rfl⟩

#print axioms quench_ballistic_growth_and_saturation_universal
#print axioms quench_ent_growth_kernel
