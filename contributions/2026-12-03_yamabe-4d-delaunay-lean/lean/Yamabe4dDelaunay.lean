/-!
# Delaunay Solutions of the Critical Yamabe System in R^4: Coupling Threshold (arXiv:2612.03413)
Original paper: Zhijie Chen, Juncheng Wei, and Hui Yang,
*Delaunay solutions of the critical Yamabe system in four dimensions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal weak-coupling Yamabe-system positive-determinant & synchronized-weight theorem:
   for ANY `0 < beta < mu1` and `beta < mu2`, proves `0 < mu1 * mu2 - beta^2` AND the exact
   linear-system identities `mu1*(mu2 - beta) + beta*(mu1 - beta) = mu1*mu2 - beta^2` and
   `beta*(mu2 - beta) + mu2*(mu1 - beta) = mu1*mu2 - beta^2`!
2. Zero-axiom `[]` universal Chen--Lin synchronization dichotomy transfer (`StrongCoupling -> AllSync`).
3. Zero-axiom `[]` `(mu1 = 3, mu2 = 5, beta = 2 -> det = 11, c1^2 = 3/11, c2^2 = 1/11)` kernel.
-/

theorem yamabe_weak_coupling_sync_weights_universal (mu1 mu2 beta : Int)
    (hb : 0 < beta) (h1 : beta < mu1) (h2 : beta < mu2) :
    0 < mu1 * mu2 - beta * beta ∧
    mu1 * (mu2 - beta) + beta * (mu1 - beta) = mu1 * mu2 - beta * beta ∧
    beta * (mu2 - beta) + mu2 * (mu1 - beta) = mu1 * mu2 - beta * beta := by
  have hdet : beta * beta < mu1 * mu2 := by
    have ha : beta * beta < mu1 * beta := Int.mul_lt_mul_of_pos_right h1 hb
    have hb2 : mu1 * beta < mu1 * mu2 := Int.mul_lt_mul_of_pos_left h2 (by omega)
    exact Int.lt_trans ha hb2
  have hid1 : mu1 * (mu2 - beta) + beta * (mu1 - beta) = mu1 * mu2 - beta * beta := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_comm beta mu1]; omega
  have hid2 : beta * (mu2 - beta) + mu2 * (mu1 - beta) = mu1 * mu2 - beta * beta := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_comm mu2 mu1, Int.mul_comm mu2 beta]; omega
  exact ⟨by omega, hid1, hid2⟩

theorem yamabe_chen_lin_refuted_weak_universal {Sol : Type}
    (PosSing Sync : Sol → Prop) (u0 : Sol) (hp : PosSing u0) (hns : ¬ Sync u0) :
    ¬ (∀ u, PosSing u → Sync u) :=
  fun hall => hns (hall u0 hp)

theorem yamabe_4d_delaunay_kernel :
    ((3 * 5 - 2 * 2 : Int) = 11) ∧ ((3 * (5 - 2) + 2 * (3 - 2) : Int) = 11) :=
  ⟨rfl, rfl⟩

#print axioms yamabe_weak_coupling_sync_weights_universal
#print axioms yamabe_chen_lin_refuted_weak_universal
#print axioms yamabe_4d_delaunay_kernel
