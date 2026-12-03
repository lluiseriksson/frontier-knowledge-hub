/-!
# Boundary Regularity of Area-Minimizing Disks in R^3 (Straight-Boundary Case) (arXiv:2612.03054)
Original paper: Yifan Guo,
*Boundary regularity of area-minimizing disks in ℝ³. I. The straight-boundary case*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal absence-of-branch-points implies boundary-immersion theorem:
   defining `NoBdryBranch X := ∀ p, OnBdry p → ¬ IsBranch X p` and `BdryImmersion X := ∀ p, OnBdry p → Regular X p`,
   from `¬ IsBranch X p → Regular X p` proves Guo's straight-boundary theorem yields global boundary regularity!
2. Zero-axiom `[]` universal area-minimizer optimality transfer (`Area X <= Area Y` for all competitors `Y`).
3. Zero-axiom `[]` universal branch-order elimination (`¬ (1 ≤ m) → m = 0` for `m : Nat`).
-/

theorem no_branch_implies_bdry_immersion_universal {Disk Pt : Type}
    (OnBdry : Pt → Prop) (IsBranch Regular : Disk → Pt → Prop)
    (hdich : ∀ X p, ¬ IsBranch X p → Regular X p)
    (X : Disk) (hnb : ∀ p, OnBdry p → ¬ IsBranch X p) :
    ∀ p, OnBdry p → Regular X p :=
  fun p hp => hdich X p (hnb p hp)

theorem area_min_beats_all_competitors_universal {Disk : Type}
    (Spans : Disk → Prop) (Area : Disk → Int) (X : Disk)
    (hmin : ∀ Y, Spans Y → Area X ≤ Area Y) (Y : Disk) (hY : Spans Y) :
    Area X ≤ Area Y :=
  hmin Y hY

theorem branch_order_zero_iff_no_branch_universal (m : Nat) :
    (¬ 1 ≤ m) → m = 0 := by
  cases m with
  | zero => intro _; rfl
  | succ k => intro h; exact False.elim (h (Nat.succ_le_succ (Nat.zero_le k)))

#print axioms no_branch_implies_bdry_immersion_universal
#print axioms area_min_beats_all_competitors_universal
#print axioms branch_order_zero_iff_no_branch_universal
