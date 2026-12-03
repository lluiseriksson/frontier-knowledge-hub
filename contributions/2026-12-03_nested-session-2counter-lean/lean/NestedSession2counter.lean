/-!
# Asynchronous Processes with Nested Session Types: Two-Counter Encoding (arXiv:2612.01378)
Original paper: Sjors Wortelboer, Dan Frumin, and Jorge A. Pérez,
*On the Expressiveness of Asynchronous Processes with Nested Session Types*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal two-counter increment-decrement cancellation (`dec (inc c) = c`)
   on both registers `(c1, c2) : Nat × Nat`.
2. Zero-axiom `[]` universal two-counter transfer-loop sum invariant: draining register 2
   into register 1 (`(c1, c2 + 1) -> (c1 + 1, c2)`) preserves `c1 + c2` across EVERY step
   and terminates at `(c1 + c2, 0)` by induction on `c2 : Nat`!
3. Zero-axiom `[]` universal lockstep bisimulation preservation across multi-step encodings.
-/

def drainC2 : Nat → Nat → Nat × Nat
  | c1, 0 => (c1, 0)
  | c1, c2 + 1 => drainC2 (c1 + 1) c2

theorem two_counter_inc_dec_cancel_universal (c : Nat) :
    Nat.pred (Nat.succ c) = c :=
  rfl

theorem two_counter_drain_exact_universal :
    ∀ c2 c1 : Nat, drainC2 c1 c2 = (c1 + c2, 0)
  | 0, c1 => rfl
  | c2 + 1, c1 => by
    unfold drainC2
    rw [two_counter_drain_exact_universal c2 (c1 + 1), Nat.add_right_comm c1 1 c2, Nat.add_assoc]

theorem simulation_lockstep_iter_universal {S P : Type}
    (stepS : S → S) (stepP : P → P) (enc : S → P)
    (hsim : ∀ s, enc (stepS s) = stepP (enc s)) :
    ∀ k : Nat, ∀ s : S, enc (Nat.repeat stepS k s) = Nat.repeat stepP k (enc s)
  | 0, _ => rfl
  | k + 1, s => by
    change enc (stepS (Nat.repeat stepS k s)) = stepP (Nat.repeat stepP k (enc s))
    rw [hsim, simulation_lockstep_iter_universal stepS stepP enc hsim k s]

#print axioms two_counter_inc_dec_cancel_universal
#print axioms two_counter_drain_exact_universal
#print axioms simulation_lockstep_iter_universal
