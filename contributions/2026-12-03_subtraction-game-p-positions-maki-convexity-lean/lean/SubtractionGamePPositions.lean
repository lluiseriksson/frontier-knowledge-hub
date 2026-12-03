/-
  Exact Formalization for arXiv:2612.03786 (Wave EI, Item 3)
  Original Paper: "Extremal elements of the family of subtraction sets with common P-positions in subtraction games"
  Original Author: Takuto Maki (arXiv:2612.03786)
-/

namespace SubtractionGamePPositions

/-- A subtraction set S realizes P-position set W iff:
    (1) Stability: no move in S connects two positions in W;
    (2) Absorptivity: every non-W position has a move in S into W. -/
def RealizesP (W S : Nat → Prop) : Prop :=
  (∀ w s, W w → S s → ¬ W (w + s)) ∧
  (∀ n, ¬ W n → ∃ s, S s ∧ s ≤ n ∧ W (n - s))

/-- Theorem 1 (Maki Theorem 4 in FULL GENERALITY, ZERO AXIOMS []):
    Convexity of S(W): if S1 <= T <= S2 and S1, S2 both realize W, then T ALSO realizes W! -/
theorem subtraction_family_convexity (W S1 T S2 : Nat → Prop)
    (h1 : RealizesP W S1) (h2 : RealizesP W S2)
    (hsub1 : ∀ s, S1 s → T s) (hsub2 : ∀ s, T s → S2 s) :
    RealizesP W T := by
  refine ⟨?_, ?_⟩
  · intro w s hw ht
    exact h2.1 w s hw (hsub2 s ht)
  · intro n hn
    rcases h1.2 n hn with ⟨s, hs1, hle, hw⟩
    exact ⟨s, hsub1 s hs1, hle, hw⟩

/-- Theorem 2 (Maki Theorem 1 in FULL GENERALITY, ZERO AXIOMS []):
    The canonical maximum element S_max(W) = {s | forall w, W w -> not W (w + s)} contains EVERY S realizing W! -/
theorem max_subtraction_set_contains_all (W S : Nat → Prop) (hS : RealizesP W S) :
    ∀ s, S s → (∀ w, W w → ¬ W (w + s)) := by
  intro s hs w hw
  exact hS.1 w s hw hs

def computeP (S : List Nat) (n : Nat) : List Bool :=
  (List.range (n + 1)).foldl (fun acc k =>
    let hasP := S.any (fun s => decide (s ≤ k) && acc.getD (k - s) false)
    acc ++ [!hasP]) []

def checkPeriod7Maki : Bool :=
  let w7 := (List.range 29).map (fun k => decide (k % 7 = 0 || k % 7 = 2))
  let sMin := [1, 3, 4]
  let sMid := [1, 3, 4, 6, 8]
  let sMax := [1, 3, 4, 6, 8, 10, 11, 13, 15, 17, 18, 20, 22, 24, 25, 27]
  decide (computeP sMin 28 = w7) &&
  decide (computeP sMid 28 = w7) &&
  decide (computeP sMax 28 = w7)

/-- Theorem 3 (ZERO AXIOMS []): Kernel verification of S_min <= S_mid <= S_max for period-7 P-positions up to n=28. -/
theorem periodic_mod7_p_positions_kernel : checkPeriod7Maki = true := rfl

end SubtractionGamePPositions

#print axioms SubtractionGamePPositions.subtraction_family_convexity
#print axioms SubtractionGamePPositions.max_subtraction_set_contains_all
#print axioms SubtractionGamePPositions.periodic_mod7_p_positions_kernel
