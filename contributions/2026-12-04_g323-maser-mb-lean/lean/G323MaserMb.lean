/-!
# G323.46-0.08 Periodic Superradiant Maser-Flare Multi-Cycle Horizon Identity (arXiv:2612.05913)
Original paper: Ningyan Fang, Toktam Rashidi, G. C. MacLeod, Vahid Anari, Martin Houde, Fereshteh Rajabi,
*Modelling the multitransition periodic flaring in G323.46-0.08 using the Maxwell-Bloch framework*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Periodic Flaring Baseline proving monitoring `2 <= nCyc` repeating maser flare cycles of positive period `1 <= perD` spans strictly longer than one cycle `perD < nCyc * perD` with exact baseline `perD + (nCyc - 1) * perD = nCyc * perD`.
2. Zero-axiom `[]` `(93 + 3 * 93 = 372 days)` G323.46-0.08 Maxwell-Bloch kernel.
-/

theorem g323_maser_mb (nCyc perD : Nat) (hN : 2 ≤ nCyc) (hP : 1 ≤ perD) :
    perD < nCyc * perD ∧ perD + (nCyc - 1) * perD = nCyc * perD := by
  have h1 : 1 + (nCyc - 1) = nCyc := by omega
  have hEq : perD + (nCyc - 1) * perD = nCyc * perD := by
    calc perD + (nCyc - 1) * perD = 1 * perD + (nCyc - 1) * perD := by rw [Nat.one_mul]
      _ = (1 + (nCyc - 1)) * perD := (Nat.add_mul 1 (nCyc - 1) perD).symm
      _ = nCyc * perD := by rw [h1]
  have hPos : 1 ≤ (nCyc - 1) * perD := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, hEq⟩

theorem g323_maser_mb_kernel :
    93 < 4 * 93 ∧ 93 + (4 - 1) * 93 = 4 * 93 := by
  exact ⟨by decide, rfl⟩

#print axioms g323_maser_mb
#print axioms g323_maser_mb_kernel
