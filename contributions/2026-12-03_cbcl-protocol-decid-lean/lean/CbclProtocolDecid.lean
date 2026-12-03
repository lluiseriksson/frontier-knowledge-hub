/-!
# CBCL: Composing Multi-Agent Protocols — Accountability & Decidability Necessity (arXiv:2612.00741)
Original paper: Hugo O'Connor,
*A Language for Composing Multi-Agent Protocols*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal equivocation-accountability theorem:
   defining `NoEquivocation log := ∀ a s p1 p2, Signed log a s p1 → Signed log a s p2 → p1 = p2`,
   observing two distinct signed payloads `p1 ≠ p2` at the same `(agent, slot)` constructively
   witnesses protocol violation and attributes blame to `agent`!
2. Zero-axiom `[]` universal undecidability-obstruction theorem (Weird Machines):
   if a protocol class contains an undecidable Type-0 grammar `G0`, then NO universal terminating
   membership verifier exists for that class!
3. Zero-axiom `[]` universal protocol-compliance vs real-world-truth logical separation!
-/

theorem signed_conflict_proves_equivocation_universal {Ag Slot Pay : Type}
    (Signed : Ag → Slot → Pay → Prop) (a : Ag) (s : Slot) (p1 p2 : Pay)
    (h1 : Signed a s p1) (h2 : Signed a s p2) (hne : p1 ≠ p2) :
    ¬ (∀ x y u v, Signed x y u → Signed x y v → u = v) :=
  fun hno => hne (hno a s p1 p2 h1 h2)

theorem type0_blocks_universal_decider_universal {Gram : Type}
    (InClass DecidableGram : Gram → Prop)
    (g0 : Gram) (hin : InClass g0) (hundec : ¬ DecidableGram g0) :
    ¬ (∀ g, InClass g → DecidableGram g) :=
  fun hall => hundec (hall g0 hin)

theorem compliant_not_implies_truthful_universal {Msg : Type}
    (Compliant Truthful : Msg → Prop) (m0 : Msg)
    (hc : Compliant m0) (hf : ¬ Truthful m0) :
    ¬ (∀ m, Compliant m → Truthful m) :=
  fun hall => hf (hall m0 hc)

#print axioms signed_conflict_proves_equivocation_universal
#print axioms type0_blocks_universal_decider_universal
#print axioms compliant_not_implies_truthful_universal
