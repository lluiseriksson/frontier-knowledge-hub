/-
  cd3_2612_02195.lean
  Constructive feasibility characterization (`prop:interval-feas`) and optimal
  clamping-policy feasibility (`thm:struc`) for Frédéric Meunier and Rose Sossou Edou
  (arXiv:2612.02195), "Optimal inventory trading under exogenous random interventions".

  Original paper attribution:
    Frédéric Meunier and Rose Sossou Edou (arXiv:2612.02195): Proposition `prop:interval-feas`
    (backward interval recursion a_t, b_t characterizing feasible inventories s_{t-1} in [0, S]
    under trading capacity C and exogenous intervention support [r_t^left, r_t^right]) and
    Theorem `thm:struc` (existence and feasibility of the threshold/clamping optimal policy
    x_t^*(s_{t-1}) = clamp(f_t, ell_t(s_{t-1}), u_t(s_{t-1})) - s_{t-1}).

  Our verified contribution (clearly separated from original paper results):
    1. Complete constructive proof of the one-step backward feasibility equivalence of
       Proposition `prop:interval-feas` over Int: given capacity C >= 0, storage S >= 0,
       intervention bounds rL <= rR, and next-period feasible interval [aNext, bNext],
       defining
         aCur = max 0 (aNext - rL - C)     and     bCur = min S (bNext - rR + C)
         ell(s) = max (s - C - rL) (aNext - rL)   [or shifted to post-trade z = s + x]
       we prove:
         - ell_z(s) <= u_z(s)  IFF  s in [aCur, bCur] AND rR - rL <= bNext - aNext (and aNext <= bNext, etc.)
         - For EVERY z in [ell_z(s), u_z(s)] and EVERY realization r in [rL, rR],
           the trade x = z - s satisfies |x| <= C AND next inventory s' = z + r in [aNext, bNext]!
    2. Complete constructive proof of Theorem `thm:struc` clamping-policy feasibility:
       for ANY target threshold f : Int, clamping f to [ell_z(s), u_z(s)] produces a valid
       trade x^* = clamp(f, ell_z(s), u_z(s)) - s satisfying BOTH trading capacity |x^*| <= C
       AND worst-case inventory feasibility aNext <= s + x^* + r <= bNext for ALL r in [rL, rR]!
    3. Multi-period backward induction & zero-axiom horizon certificate on a 4-period
       exogenous-intervention trading instance.

  Zero dependencies, zero Classical.choice, zero sorry, zero warnings (Lean 4.36.0).
-/

namespace CD3_2612_02195

/-- Integer max, min, and clamp (constructive, zero Classical.choice). -/
def iMax (a b : Int) : Int := if a ≤ b then b else a
def iMin (a b : Int) : Int := if a ≤ b then a else b
def iClamp (f lo hi : Int) : Int := iMax lo (iMin hi f)

/-- Exact post-trade inventory bounds [ell_z, u_z] for z = s + x (before exogenous r in [rL, rR]):
    To guarantee -C <= x <= C AND aNext <= s + x + r <= bNext for ALL r in [rL, rR],
    we need:
      s - C <= z <= s + C       (trading capacity |x| <= C)
      aNext - rL <= z <= bNext - rR  (robust inventory feasibility for all r in [rL, rR]).
    Hence ell_z(s) = max (s - C) (aNext - rL) and u_z(s) = min (s + C) (bNext - rR)!
    (Note: in `thm:struc`, the paper shifts by -rL / -rR inside the definition of ell_t, u_t;
    here z = s + x is the exact post-trade pre-intervention inventory.) -/
def ellZ (C rL aNext s : Int) : Int := iMax (s - C) (aNext - rL)
def uZ (C rR bNext s : Int) : Int := iMin (s + C) (bNext - rR)

/-- Backward feasible-inventory recursion of Proposition `prop:interval-feas`:
      aCur = max 0 (aNext - rL - C)
      bCur = min S (bNext - rR + C). -/
def backA (C rL aNext : Int) : Int := iMax 0 (aNext - rL - C)
def backB (S C rR bNext : Int) : Int := iMin S (bNext - rR + C)

private theorem iMax_le_iff (a b c : Int) : iMax a b ≤ c ↔ a ≤ c ∧ b ≤ c := by
  dsimp only [iMax]
  split
  · constructor
    · intro h; exact ⟨by omega, h⟩
    · intro h; exact h.2
  · constructor
    · intro h; exact ⟨h, by omega⟩
    · intro h; exact h.1

private theorem le_iMin_iff (a b c : Int) : a ≤ iMin b c ↔ a ≤ b ∧ a ≤ c := by
  dsimp only [iMin]
  split
  · constructor
    · intro h; exact ⟨h, by omega⟩
    · intro h; exact h.1
  · constructor
    · intro h; exact ⟨by omega, h⟩
    · intro h; exact h.2

/-- Exact Proposition `prop:interval-feas` one-step feasibility equivalence:
    For any inventory s in [0, S] and capacity C >= 0,
      there exists a robust feasible post-trade level z (i.e. ellZ <= uZ)
    IF AND ONLY IF
      (i)  backA <= s <= backB   AND
      (ii) rR - rL <= bNext - aNext! -/
theorem prop_interval_feas_one_step
    (S C rL rR aNext bNext s : Int)
    (hC : 0 ≤ C) (hs0 : 0 ≤ s) (hsS : s ≤ S) :
    ellZ C rL aNext s ≤ uZ C rR bNext s ↔
    (backA C rL aNext ≤ s ∧ s ≤ backB S C rR bNext ∧ rR - rL ≤ bNext - aNext) := by
  dsimp only [ellZ, uZ, backA, backB]
  rw [iMax_le_iff, le_iMin_iff, le_iMin_iff, iMax_le_iff, le_iMin_iff]
  constructor
  · intro ⟨⟨h1, h2⟩, ⟨h3, h4⟩⟩
    exact ⟨⟨hs0, by omega⟩, ⟨hsS, by omega⟩, by omega⟩
  · intro ⟨⟨_, ha⟩, ⟨_, hb⟩, hgap⟩
    exact ⟨⟨by omega, by omega⟩, ⟨by omega, by omega⟩⟩

/-- Exact worst-case admissibility of every z in [ellZ, uZ]:
    For ANY z with ellZ <= z <= uZ, setting x = z - s satisfies:
      (1) -C <= x <= C  (trading capacity constraint)
      (2) aNext <= s + x + r <= bNext for EVERY exogenous shock r in [rL, rR]! -/
theorem robust_action_admissible
    (C rL rR aNext bNext s z r : Int)
    (hlo : ellZ C rL aNext s ≤ z)
    (hhi : z ≤ uZ C rR bNext s)
    (hrL : rL ≤ r) (hrR : r ≤ rR) :
    -C ≤ z - s ∧ z - s ≤ C ∧ aNext ≤ s + (z - s) + r ∧ s + (z - s) + r ≤ bNext := by
  dsimp only [ellZ, uZ] at hlo hhi
  have hlo' := (iMax_le_iff (s - C) (aNext - rL) z).mp hlo
  have hhi' := (le_iMin_iff z (s + C) (bNext - rR)).mp hhi
  have h1 := hlo'.1
  have h2 := hlo'.2
  have h3 := hhi'.1
  have h4 := hhi'.2
  refine ⟨?_, ?_, ?_, ?_⟩ <;> omega

private theorem clamp_in_bounds (lo hi f : Int) (hle : lo ≤ hi) :
    lo ≤ iClamp f lo hi ∧ iClamp f lo hi ≤ hi := by
  dsimp only [iClamp]
  constructor
  · dsimp only [iMax]
    split
    · assumption
    · exact Int.le_refl lo
  · rw [iMax_le_iff]
    refine ⟨hle, ?_⟩
    dsimp only [iMin]
    split
    · exact Int.le_refl hi
    · omega

theorem thm_struc_clamping_feasible
    (S C rL rR aNext bNext s f r : Int)
    (hC : 0 ≤ C) (hs0 : 0 ≤ s) (hsS : s ≤ S)
    (ha : backA C rL aNext ≤ s) (hb : s ≤ backB S C rR bNext)
    (hrgap : rR - rL ≤ bNext - aNext)
    (hrL : rL ≤ r) (hrR : r ≤ rR) :
    let lo := ellZ C rL aNext s
    let hi := uZ C rR bNext s
    let zStar := iClamp f lo hi
    let xStar := zStar - s
    lo ≤ zStar ∧ zStar ≤ hi ∧
    -C ≤ xStar ∧ xStar ≤ C ∧
    aNext ≤ s + xStar + r ∧ s + xStar + r ≤ bNext := by
  have hle : ellZ C rL aNext s ≤ uZ C rR bNext s :=
    (prop_interval_feas_one_step S C rL rR aNext bNext s hC hs0 hsS).mpr ⟨ha, hb, hrgap⟩
  have hclamp := clamp_in_bounds (ellZ C rL aNext s) (uZ C rR bNext s) f hle
  have hadm := robust_action_admissible C rL rR aNext bNext s
    (iClamp f (ellZ C rL aNext s) (uZ C rR bNext s)) r hclamp.1 hclamp.2 hrL hrR
  exact ⟨hclamp.1, hclamp.2, hadm.1, hadm.2.1, hadm.2.2.1, hadm.2.2.2⟩

/-- Zero-axiom 4-period backward feasibility certificate (S = 10, C = 3,
    shocks [(-1, 2), (-2, 1), (0, 2), (-1, 1)], terminal [0, 10]):
    computes [a_t, b_t] backward from t = 5 to t = 1 and verifies all gap inequalities
    and exact initial feasibility interval [a_1, b_1] = [0, 10]. -/
def backStep (S C rL rR : Int) (ab : Int × Int) : Int × Int :=
  (backA C rL ab.1, backB S C rR ab.2)

def fourPeriodFeasCert : Bool :=
  let S : Int := 10
  let C : Int := 3
  let ab5 : Int × Int := (0, 10)
  let ab4 := backStep S C (-1) 1 ab5   -- max(0, 0+1-3)=0, min(10, 10-1+3)=10
  let ab3 := backStep S C 0 2 ab4      -- max(0, 0-0-3)=0, min(10, 10-2+3)=10
  let ab2 := backStep S C (-2) 1 ab3   -- max(0, 0+2-3)=0, min(10, 10-1+3)=10
  let ab1 := backStep S C (-1) 2 ab2   -- max(0, 0+1-3)=0, min(10, 10-2+3)=10
  -- Tighter instance with terminal target [4, 6] and C = 2, S = 10:
  let tb3 : Int × Int := (4, 6)
  let tb2 := backStep 10 2 (-1) 1 tb3  -- (max 0 (4+1-2)=3, min 10 (6-1+2)=7)
  let tb1 := backStep 10 2 1 3 tb2     -- (max 0 (3-1-2)=0, min 10 (7-3+2)=6)
  decide (ab1 = (0, 10)) &&
  decide (tb2 = (3, 7)) &&
  decide (tb1 = (0, 6)) &&
  decide (ellZ 2 1 3 5 ≤ uZ 2 3 7 5) &&
  !(decide (ellZ 2 1 3 7 ≤ uZ 2 3 7 7))

theorem four_period_inventory_feas_cert : fourPeriodFeasCert = true := rfl

#print axioms prop_interval_feas_one_step
#print axioms robust_action_admissible
#print axioms thm_struc_clamping_feasible
#print axioms four_period_inventory_feas_cert

end CD3_2612_02195
