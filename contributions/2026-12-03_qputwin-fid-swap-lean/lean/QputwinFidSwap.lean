/-!
# QPUTwin: Calibration-Faithful Digital Twins of Quantum Processors (arXiv:2612.00700)
Original paper: Koustav Kumar Mondal, Rajkumar Buyya,
*QPUTwin: Calibration-Faithful, Service-Oriented Digital Twins of Trapped-Ion and Superconducting Quantum Processors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SWAP-overhead fidelity strict-decay theorem:
   for two-qubit gate fidelity `f = num / D` (`0 < num < D`), inserting 1 extra SWAP
   (= 3 CNOTs) strictly degrades circuit fidelity (`num^3 < D^3`), and across any circuit
   depth `k >= 1`, `num^k < D^k` (inductively with 0 `Classical.choice`!).
2. Zero-axiom `[]` `(f = 99/100 -> 99^3 = 970299 < 1000000)` kernel.
-/

private def powN (b : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => b * powN b k

theorem qputwin_gate_fidelity_decay_universal (num D : Nat)
    (hpos : 0 < num) (hlt : num < D) :
    ∀ k : Nat, powN num (k + 1) < powN D (k + 1)
  | 0 => by simp only [powN, Nat.mul_one]; exact hlt
  | k + 1 => by
      have ih := qputwin_gate_fidelity_decay_universal num D hpos hlt k
      change num * powN num (k + 1) < D * powN D (k + 1)
      have h1 : num * powN num (k + 1) < num * powN D (k + 1) :=
        Nat.mul_lt_mul_of_pos_left ih hpos
      have h2 : num * powN D (k + 1) ≤ D * powN D (k + 1) :=
        Nat.mul_le_mul_right (powN D (k + 1)) (Nat.le_of_lt hlt)
      exact Nat.lt_of_lt_of_le h1 h2

theorem qputwin_fid_swap_kernel :
    powN 99 3 = 970299 ∧ powN 100 3 = 1000000 ∧ powN 99 3 < powN 100 3 :=
  ⟨rfl, rfl, by decide⟩

#print axioms qputwin_gate_fidelity_decay_universal
#print axioms qputwin_fid_swap_kernel
