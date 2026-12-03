/-!
# Multi Surface Attack: An Agent Is Only as Safe as Its Weakest Surface (arXiv:2612.04309)
Original paper: Md Touhidul Islam, Khan Thamid Hasan, Md Shah Imran Shovon, Alaena Jayden Flores, Mark Tehranipoor et al.,
*Multi Surface Attack: An Agent Is Only as Safe as Its Weakest Surface*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal weakest-surface vulnerability dominance theorem:
   for ANY nonempty list of agent attack surfaces `asrs : List Int`, proves inductively that
   `listMax asrs` upper-bounds EVERY surface (`∀ a ∈ asrs, a ≤ listMax asrs`) — so an adversary
   free to pick the attack surface always achieves at least the baseline surface ASR!
2. Zero-axiom `[]` universal safety-conjunction weakest-link refutation:
   if ANY single surface `s0` is vulnerable (`¬ Safe s0`), the agent is NOT all-surface safe!
-/

def listMax : List Int → Int
  | [] => 0
  | [x] => x
  | x :: y :: rest => max x (listMax (y :: rest))

theorem weakest_surface_dominates_all_universal :
    ∀ (xs : List Int) (a : Int), a ∈ xs → a ≤ listMax xs
  | [], _, ha => nomatch ha
  | [x], a, ha => by
    cases ha with
    | head => exact Int.le_refl x
    | tail _ h => nomatch h
  | x :: y :: rest, a, ha => by
    change a ≤ max x (listMax (y :: rest))
    cases ha with
    | head => exact Int.le_max_left x _
    | tail _ hmem =>
      exact Int.le_trans (weakest_surface_dominates_all_universal (y :: rest) a hmem)
        (Int.le_max_right x _)

theorem single_vuln_surface_breaks_agent_safety_universal {Surf : Type}
    (Safe : Surf → Prop) (s0 : Surf) (hvuln : ¬ Safe s0) :
    ¬ (∀ s, Safe s) :=
  fun hall => hvuln (hall s0)

#print axioms weakest_surface_dominates_all_universal
#print axioms single_vuln_surface_breaks_agent_safety_universal
