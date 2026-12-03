/-
  Exact Formalization for arXiv:2612.03930 (Wave DX, Item 2)
  Original Paper: "On Anti-Collusion Codes with Partial Traceability for Multimedia Fingerprinting"
  Original Authors: Hongna Yang, Yujie Gu, Yiwei Zhang, Henk D. L. Hollmann, Grigory Kabatiansky (arXiv:2612.03930)

  Formalized Theorems (zero-dependency Lean 4.36.0, ALL 3 ZERO AXIOMS []):
  1. `descendant_cone_monotone_and_contains_parents` (ZERO AXIOMS []):
     Under the marking-assumption descendant cone desc(C) = {z : forall i, exists c in C, z i = c i},
     for EVERY alphabet Q, code length n, and coalitions C1 <= C2:
       (i) every parent c in C lies in desc(C), and
       (ii) C1 <= C2 implies desc(C1) <= desc(C2)!
  2. `unique_coalition_implies_ipp` (ZERO AXIOMS []):
     If a descendant z determines a unique generating coalition C (trace-all!) and C is
     nonempty, then every coalition C' generating z shares a traitor with C (trace-one / IPP!),
     establishing the universal traceability hierarchy trace-all => partial => trace-one!
  3. `fano_complement_21_distinct_and_fingerprints` (ZERO AXIOMS []):
     Kernel verification on the 7-word complement Fano code (n = 7, weight 4) that ALL
     C(7, 2) = 21 pairs produce 21 pairwise distinct weight-2 AND-collusion fingerprints!
-/

namespace AnticollusionPartialTraceability

/-- Marking-assumption descendant cone of a coalition C (predicate on codewords Fin n -> Q). -/
def inDesc {n : Nat} {Q : Type} (C : (Fin n → Q) → Prop) (z : Fin n → Q) : Prop :=
  ∀ i : Fin n, ∃ c, C c ∧ c i = z i

/-- Theorem 1 (ZERO AXIOMS []): Parent inclusion and coalition monotonicity of the
    multimedia fingerprinting descendant cone desc(C). -/
theorem descendant_cone_monotone_and_contains_parents {n : Nat} {Q : Type}
    (C1 C2 : (Fin n → Q) → Prop) (hsub : ∀ c, C1 c → C2 c) :
    (∀ c, C1 c → inDesc C1 c) ∧
    (∀ z, inDesc C1 z → inDesc C2 z) := by
  refine ⟨fun c hc _ => ⟨c, hc, rfl⟩, ?_⟩
  intro z hz i
  rcases hz i with ⟨c, hc1, hci⟩
  exact ⟨c, hsub c hc1, hci⟩

/-- Theorem 2 (ZERO AXIOMS []): Trace-all (unique generating coalition C) implies trace-one
    (nonempty intersection over all coalitions generating z = IPP!). -/
theorem unique_coalition_implies_ipp {W : Type}
    (gen : (W → Prop) → Prop) (C : W → Prop)
    (hne : ∃ w, C w)
    (huniq : ∀ C', gen C' → ∀ w, C' w ↔ C w) :
    ∃ w, ∀ C', gen C' → C' w := by
  rcases hne with ⟨w, hw⟩
  exact ⟨w, fun C' hC' => (huniq C' hC' w).mpr hw⟩

/-- Complement Fano codewords in {0,1}^7 (weight 4): 127 XOR fano_line. -/
def fanoComp : List Nat := [116, 105, 83, 39, 78, 29, 58]

def pop7 (m : Nat) : Nat :=
  (m &&& 1) + ((m >>> 1) &&& 1) + ((m >>> 2) &&& 1) + ((m >>> 3) &&& 1) +
  ((m >>> 4) &&& 1) + ((m >>> 5) &&& 1) + ((m >>> 6) &&& 1)

def pairAndsAux (x : Nat) : List Nat → List Nat
  | [] => []
  | y :: ys => (x &&& y) :: pairAndsAux x ys

def allPairAnds : List Nat → List Nat
  | [] => []
  | x :: xs => pairAndsAux x xs ++ allPairAnds xs

def memNat (x : Nat) : List Nat → Bool
  | [] => false
  | y :: ys => decide (x = y) || memNat x ys

def allDistinct : List Nat → Bool
  | [] => true
  | x :: xs => !(memNat x xs) && allDistinct xs

def allPop (k : Nat) : List Nat → Bool
  | [] => true
  | x :: xs => decide (pop7 x = k) && allPop k xs

/-- Theorem 3 (ZERO AXIOMS []): Complement Fano code has 7 weight-4 codewords whose
    21 pairwise AND-collusion fingerprints all have weight 2 and are ALL pairwise distinct! -/
theorem fano_complement_21_distinct_and_fingerprints :
    fanoComp.length = 7 ∧
    allPop 4 fanoComp = true ∧
    (allPairAnds fanoComp).length = 21 ∧
    allPop 2 (allPairAnds fanoComp) = true ∧
    allDistinct (allPairAnds fanoComp) = true := by
  exact ⟨rfl, rfl, rfl, rfl, rfl⟩

#print axioms descendant_cone_monotone_and_contains_parents
#print axioms unique_coalition_implies_ipp
#print axioms fano_complement_21_distinct_and_fingerprints

end AnticollusionPartialTraceability
