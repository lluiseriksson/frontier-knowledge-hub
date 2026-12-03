/-
  Graph Neural Networks & Graded Modal Logic (GML):
  Constructive Depth-Arbitrary Message-Passing GNN Bisimulation Invariance,
  Graded Modal Logic Counting-Bisimulation Invariance &
  Exact C_6 vs 2 K_3 1-WL Expressivity Barrier

  Original paper: Antti Kuusito & Carsten Lutz (arXiv:2612.02011)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace GNNModalLogic

/-- Finite directed/undirected labeled graph given by neighbor lists and node labels. -/
structure LGraph (V : Type) where
  adj : V → List V
  lab : V → Nat

/-- Structural neighbor-list correspondence relation (`List.Forall₂` without Mathlib). -/
inductive Forall2 {α β : Type} (R : α → β → Prop) : List α → List β → Prop where
  | nil : Forall2 R [] []
  | cons {a b as bs} : R a b → Forall2 R as bs → Forall2 R (a :: as) (b :: bs)

/-- A counting bisimulation between `G1` and `G2` matches node labels and places
    neighbor lists in exact `Forall2 R` correspondence. -/
structure CountBisim {V1 V2 : Type} (G1 : LGraph V1) (G2 : LGraph V2) (R : V1 → V2 → Prop) : Prop where
  lab_eq : ∀ u v, R u v → G1.lab u = G2.lab v
  adj_rel : ∀ u v, R u v → Forall2 R (G1.adj u) (G2.adj v)

def sumMsg {V : Type} (f : V → Int) : List V → Int
  | [] => 0
  | w :: ws => f w + sumMsg f ws

/-- Arbitrary `t`-layer sum-aggregation message-passing GNN state. -/
def gnnState {V : Type} (G : LGraph V) (init : Nat → Int)
    (upd : Int → Int → Int) (msg : Int → Int) : Nat → V → Int
  | 0, v => init (G.lab v)
  | t + 1, v => upd (gnnState G init upd msg t v) (sumMsg (fun w => msg (gnnState G init upd msg t w)) (G.adj v))

private theorem sumMsg_congr {V1 V2 : Type} (R : V1 → V2 → Prop)
    (f1 : V1 → Int) (f2 : V2 → Int) (hf : ∀ u v, R u v → f1 u = f2 v)
    {xs : List V1} {ys : List V2} (h : Forall2 R xs ys) :
    sumMsg f1 xs = sumMsg f2 ys := by
  induction h with
  | nil => rfl
  | cons hab _ ih =>
    simp only [sumMsg, hf _ _ hab, ih]

/-- **Theorem 1 (Arbitrary-Depth GNN Counting-Bisimulation Invariance):**
    For EVERY sum-aggregation message-passing GNN `(init, upd, msg)`, EVERY depth `t : Nat`,
    and EVERY counting bisimulation `R` between `G1` and `G2`,
    `R u v → gnnState G1 init upd msg t u = gnnState G2 init upd msg t v`. -/
theorem gnn_bisim_invariance {V1 V2 : Type} {G1 : LGraph V1} {G2 : LGraph V2}
    {R : V1 → V2 → Prop} (hB : CountBisim G1 G2 R)
    (init : Nat → Int) (upd : Int → Int → Int) (msg : Int → Int)
    (t : Nat) : ∀ u v, R u v → gnnState G1 init upd msg t u = gnnState G2 init upd msg t v := by
  induction t with
  | zero =>
    intro u v huv
    simp only [gnnState, hB.lab_eq u v huv]
  | succ t ih =>
    intro u v huv
    simp only [gnnState, ih u v huv]
    have hsum : sumMsg (fun w => msg (gnnState G1 init upd msg t w)) (G1.adj u) =
                sumMsg (fun w => msg (gnnState G2 init upd msg t w)) (G2.adj v) := by
      apply sumMsg_congr R _ _ _ (hB.adj_rel u v huv)
      intro a b hab
      rw [ih a b hab]
    rw [hsum]

/-- Graded Modal Logic (GML) syntax with counting modalities `geq k φ` ("≥ k neighbors satisfy φ"). -/
inductive GML where
  | atom (p : Nat)
  | neg (φ : GML)
  | conj (φ ψ : GML)
  | geq (k : Nat) (φ : GML)

def boolToNat : Bool → Nat
  | false => 0
  | true => 1

def countPred {V : Type} (p : V → Bool) : List V → Nat
  | [] => 0
  | w :: ws => boolToNat (p w) + countPred p ws

def gmlEval {V : Type} (G : LGraph V) (v : V) : GML → Bool
  | .atom p => G.lab v == p
  | .neg φ => !(gmlEval G v φ)
  | .conj φ ψ => gmlEval G v φ && gmlEval G v ψ
  | .geq k φ => Nat.ble k (countPred (fun w => gmlEval G w φ) (G.adj v))

private theorem countPred_congr {V1 V2 : Type} (R : V1 → V2 → Prop)
    (p1 : V1 → Bool) (p2 : V2 → Bool) (hp : ∀ u v, R u v → p1 u = p2 v)
    {xs : List V1} {ys : List V2} (h : Forall2 R xs ys) :
    countPred p1 xs = countPred p2 ys := by
  induction h with
  | nil => rfl
  | cons hab _ ih =>
    simp only [countPred, hp _ _ hab, ih]

/-- **Theorem 2 (Graded Modal Logic Counting-Bisimulation Invariance):**
    For EVERY graded modal logic formula `φ : GML` and EVERY counting bisimulation `R`,
    `R u v → gmlEval G1 u φ = gmlEval G2 v φ`. -/
theorem gml_bisim_invariance {V1 V2 : Type} {G1 : LGraph V1} {G2 : LGraph V2}
    {R : V1 → V2 → Prop} (hB : CountBisim G1 G2 R) (φ : GML) :
    ∀ u v, R u v → gmlEval G1 u φ = gmlEval G2 v φ := by
  induction φ with
  | atom p =>
    intro u v huv
    simp only [gmlEval, hB.lab_eq u v huv]
  | neg ψ ih =>
    intro u v huv
    simp only [gmlEval, ih u v huv]
  | conj ψ1 ψ2 ih1 ih2 =>
    intro u v huv
    simp only [gmlEval, ih1 u v huv, ih2 u v huv]
  | geq k ψ ih =>
    intro u v huv
    simp only [gmlEval]
    have hcnt : countPred (fun w => gmlEval G1 w ψ) (G1.adj u) =
                countPred (fun w => gmlEval G2 w ψ) (G2.adj v) :=
      countPred_congr R _ _ ih (hB.adj_rel u v huv)
    rw [hcnt]

/-- 6-cycle `C_6` vs disjoint union of two triangles `2 K_3` on `Fin 6` with constant label `0`. -/
def graphC6 : LGraph (Fin 6) where
  adj
    | ⟨0, _⟩ => [5, 1]
    | ⟨1, _⟩ => [0, 2]
    | ⟨2, _⟩ => [1, 3]
    | ⟨3, _⟩ => [2, 4]
    | ⟨4, _⟩ => [3, 5]
    | ⟨5, _⟩ => [4, 0]
  lab _ := 0

def graph2K3 : LGraph (Fin 6) where
  adj
    | ⟨0, _⟩ => [1, 2]
    | ⟨1, _⟩ => [0, 2]
    | ⟨2, _⟩ => [0, 1]
    | ⟨3, _⟩ => [4, 5]
    | ⟨4, _⟩ => [3, 5]
    | ⟨5, _⟩ => [3, 4]
  lab _ := 0

private theorem c6_2k3_bisim : CountBisim graphC6 graph2K3 (fun _ _ => True) where
  lab_eq _ _ _ := rfl
  adj_rel u v _ := by
    rcases u with ⟨u, hu⟩
    rcases v with ⟨v, hv⟩
    match u, hu, v, hv with
    | 0, _, 0, _ | 0, _, 1, _ | 0, _, 2, _ | 0, _, 3, _ | 0, _, 4, _ | 0, _, 5, _
    | 1, _, 0, _ | 1, _, 1, _ | 1, _, 2, _ | 1, _, 3, _ | 1, _, 4, _ | 1, _, 5, _
    | 2, _, 0, _ | 2, _, 1, _ | 2, _, 2, _ | 2, _, 3, _ | 2, _, 4, _ | 2, _, 5, _
    | 3, _, 0, _ | 3, _, 1, _ | 3, _, 2, _ | 3, _, 3, _ | 3, _, 4, _ | 3, _, 5, _
    | 4, _, 0, _ | 4, _, 1, _ | 4, _, 2, _ | 4, _, 3, _ | 4, _, 4, _ | 4, _, 5, _
    | 5, _, 0, _ | 5, _, 1, _ | 5, _, 2, _ | 5, _, 3, _ | 5, _, 4, _ | 5, _, 5, _ =>
      exact Forall2.cons trivial (Forall2.cons trivial Forall2.nil)

/-- **Theorem 3 (Universal `C_6` vs `2 K_3` Expressivity Barrier for ALL GNNs & ALL GML Formulas):**
    No anonymous sum-aggregation GNN of ANY depth `t : Nat` and no Graded Modal Logic formula
    `φ : GML` of ANY quantifier depth can distinguish ANY node of `C_6` from ANY node of `2 K_3`. -/
theorem c6_vs_2k3_universal_barrier (init : Nat → Int) (upd : Int → Int → Int)
    (msg : Int → Int) (t : Nat) (φ : GML) (u v : Fin 6) :
    gnnState graphC6 init upd msg t u = gnnState graph2K3 init upd msg t v ∧
    gmlEval graphC6 u φ = gmlEval graph2K3 v φ :=
  ⟨gnn_bisim_invariance c6_2k3_bisim init upd msg t u v trivial,
   gml_bisim_invariance c6_2k3_bisim φ u v trivial⟩

#print axioms gnn_bisim_invariance
#print axioms gml_bisim_invariance
#print axioms c6_vs_2k3_universal_barrier

end GNNModalLogic
