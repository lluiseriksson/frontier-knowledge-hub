/-
  arXiv:2612.10738 — Monotone Co-Design Potential Equilibria & Interconnection Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CodesignPotentialEquilibrium

def devGap (uNew uOld : Int) : Int := uNew - uOld
def feasibleMargin (prov req : Int) : Int := prov - req
def dpJoin (r1 r2 : Int) : Int := max r1 r2
def dpMeet (p1 p2 : Int) : Int := min p1 p2

theorem potential_max_no_dev {pNew pOld uNew uOld : Int}
    (hp : pNew <= pOld) (_hAlign : pOld < pNew -> uOld < uNew)
    (hConverse : uOld < uNew -> pOld < pNew) :
    uNew <= uOld := by
  by_cases hlt : uOld < uNew
  · have hplt := hConverse hlt
    exact absurd hplt (Int.not_lt.mpr hp)
  · exact Int.not_lt.mp hlt

theorem cardinal_potential_max_eq {pNew pOld uNew uOld : Int}
    (hp : pNew <= pOld) (hEq : uNew - uOld = pNew - pOld) :
    uNew <= uOld := by
  have hd : uNew - uOld <= 0 := by
    rw [hEq]
    exact Int.neg_nonneg.mp (by rw [Int.neg_sub]; exact Int.sub_nonneg.mpr hp)
  exact Int.sub_nonneg.mp (by
    have hneg : 0 <= -(uNew - uOld) := Int.neg_nonneg.mpr hd
    rw [Int.neg_sub] at hneg
    exact hneg)

theorem exact_potential_monotone {pNew pOld uNew uOld : Int}
    (hEq : uNew - uOld = pNew - pOld) (hp : pOld < pNew) :
    uOld < uNew := by
  have h1 : 0 < pNew - pOld := Int.sub_pos.mpr hp
  rw [← hEq] at h1
  exact Int.sub_pos.mp h1

theorem dev_gap_add (u0 u1 u2 : Int) :
    devGap u2 u1 + devGap u1 u0 = devGap u2 u0 := by
  unfold devGap
  have p1 : u2 - u1 = u2 + -u1 := Int.sub_eq_add_neg
  have p2 : u1 - u0 = u1 + -u0 := Int.sub_eq_add_neg
  rw [p1, p2]
  rw [Int.add_assoc u2 (-u1) (u1 + -u0), ← Int.add_assoc (-u1) u1 (-u0), Int.add_left_neg, Int.zero_add]
  exact (Int.sub_eq_add_neg).symm

theorem dev_gap_self (u : Int) : devGap u u = 0 := Int.sub_self u

theorem dev_gap_antisymm (u v : Int) : devGap u v = -(devGap v u) := by
  unfold devGap
  rw [Int.neg_sub]

theorem feasible_margin_nonneg {prov req : Int} (h : req <= prov) :
    0 <= feasibleMargin prov req :=
  Int.sub_nonneg.mpr h

theorem feasible_margin_pos {prov req : Int} (h : req < prov) :
    0 < feasibleMargin prov req :=
  Int.sub_pos.mpr h

theorem feasible_trans {r1 p1 r2 p2 : Int}
    (h1 : r1 <= p1) (h12 : p1 <= r2) (h2 : r2 <= p2) :
    r1 <= p2 :=
  Int.le_trans h1 (Int.le_trans h12 h2)

theorem feasible_series_margin {r1 p1 r2 p2 : Int}
    (_h1 : r1 <= p1) (h12 : p1 <= r2) (_h2 : r2 <= p2) :
    feasibleMargin p1 r1 + feasibleMargin p2 r2 <= feasibleMargin p2 r1 := by
  unfold feasibleMargin
  have hsum : (p1 - r1) + (p2 - r2) <= (p1 - r1) + (p2 - p1) :=
    Int.add_le_add_left (Int.sub_le_sub_left h12 p2) (p1 - r1)
  have htel : (p1 - r1) + (p2 - p1) = p2 - r1 := by
    have a1 : p1 - r1 = p1 + -r1 := Int.sub_eq_add_neg
    have a2 : p2 - p1 = p2 + -p1 := Int.sub_eq_add_neg
    rw [a1, a2, Int.add_comm p1 (-r1), Int.add_assoc (-r1) p1 (p2 + -p1)]
    rw [Int.add_comm p1 (p2 + -p1), Int.add_assoc p2 (-p1) p1, Int.add_left_neg, Int.add_zero]
    rw [Int.add_comm (-r1) p2]
    exact (Int.sub_eq_add_neg).symm
  rw [← htel]
  exact hsum

theorem feasible_zero_margin (r : Int) : feasibleMargin r r = 0 := Int.sub_self r

theorem dp_join_comm (r1 r2 : Int) : dpJoin r1 r2 = dpJoin r2 r1 := Int.max_comm r1 r2

theorem dp_join_assoc (r1 r2 r3 : Int) :
    dpJoin (dpJoin r1 r2) r3 = dpJoin r1 (dpJoin r2 r3) := by
  unfold dpJoin
  rcases Int.le_total r1 r2 with h12 | h21 <;> rcases Int.le_total r2 r3 with h23 | h32
  · rw [Int.max_eq_right h12, Int.max_eq_right h23, Int.max_eq_right (Int.le_trans h12 h23)]
  · rw [Int.max_eq_right h12, Int.max_eq_left h32, Int.max_eq_right h12]
  · rw [Int.max_eq_left h21, Int.max_eq_right h23]
  · rw [Int.max_eq_left h21, Int.max_eq_left h32, Int.max_eq_left (Int.le_trans h32 h21), Int.max_eq_left h21]

theorem dp_join_idem (r : Int) : dpJoin r r = r := Int.max_self r

theorem dp_join_ge_left (r1 r2 : Int) : r1 <= dpJoin r1 r2 := Int.le_max_left r1 r2

theorem dp_join_ge_right (r1 r2 : Int) : r2 <= dpJoin r1 r2 := Int.le_max_right r1 r2

theorem dp_join_lub {r1 r2 cap : Int} (h1 : r1 <= cap) (h2 : r2 <= cap) :
    dpJoin r1 r2 <= cap := Int.max_le.mpr ⟨h1, h2⟩

theorem dp_meet_comm (p1 p2 : Int) : dpMeet p1 p2 = dpMeet p2 p1 := Int.min_comm p1 p2

theorem dp_meet_le_left (p1 p2 : Int) : dpMeet p1 p2 <= p1 := Int.min_le_left p1 p2

theorem dp_meet_glb {p1 p2 lo : Int} (h1 : lo <= p1) (h2 : lo <= p2) :
    lo <= dpMeet p1 p2 := Int.le_min.mpr ⟨h1, h2⟩

end CodesignPotentialEquilibrium
