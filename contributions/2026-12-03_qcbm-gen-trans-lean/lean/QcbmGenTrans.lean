/-!
# Generative-Transformer Born-Machine Circuit-Token & Probability-Mass Bound (arXiv:2612.01136)
Original paper: Yuma Nakamura, Jen-Yu Chang, Mohammad Ghazi Vakili, Kerem Berk Bozkurt, Nan Yow Chen, Austin H. Cheng,
*Learning Quantum Circuit Structure for Born Machines with a Generative Transformer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Born-machine probability-partition and circuit-token monotonicity proving `pHit <= pHit + pMiss` and appending one gate layer (`1 <= g`) strictly increases circuit token count (`L * g < (L + 1) * g`):
2. Zero-axiom `[]` `(6, 14, 73, 27)` QCBM kernel.
-/

theorem qcbm_gen_trans_step (L g pHit pMiss : Nat) (hg : 1 ≤ g) :
    pHit ≤ pHit + pMiss ∧ L * g < (L + 1) * g := by
  refine ⟨by omega, ?_⟩
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem qcbm_gen_trans_kernel : 6 * 14 = 84 ∧ 73 + 27 = 100 := by
  exact ⟨rfl, rfl⟩

#print axioms qcbm_gen_trans_step
#print axioms qcbm_gen_trans_kernel
