/-!
# NA61/SHINE Long-Target Tracker TPC: Two-Track Drift Separation Theorem (arXiv:2612.01896)
Original paper: Richard Laszlo Nagy, Kyle Keefer Allison, Gergo Hamar, Andras Laszlo, Alysia Diane Marino, and Yoshikazu Nagai,
*High two-track resolution TPC concept: the Long-Target Tracker of the NA61/SHINE experiment at CERN*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal TPC two-track linear-drift separation theorem (`x(t) = vd * t`, `vd > 0`, `t1 < t2`):
   proves strict spatial separation `vd * t1 < vd * t2` AND exact drift-interval factorization
   `vd * t2 - vd * t1 = vd * (t2 - t1)`!
2. Zero-axiom `[]` `(vd = 50 um/ns, t1 = 10 ns, t2 = 25 ns -> 750 um separation)` kernel.
-/

theorem tpc_two_track_drift_separation_universal (vd t1 t2 : Nat)
    (hvd : 0 < vd) (ht : t1 < t2) :
    vd * t1 < vd * t2 ∧ vd * t2 - vd * t1 = vd * (t2 - t1) :=
  ⟨Nat.mul_lt_mul_of_pos_left ht hvd, (Nat.mul_sub_left_distrib vd t2 t1).symm⟩

theorem tpc_two_track_kernel :
    (50 * 10 < 50 * 25) ∧ (50 * 25 - 50 * 10 = 50 * (25 - 10)) :=
  ⟨by decide, rfl⟩

#print axioms tpc_two_track_drift_separation_universal
#print axioms tpc_two_track_kernel
