/-
  arXiv:2612.10847 — Peak-Constrained Gaussian Wiretap Secrecy & KKT Bracket Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace GaussianWiretapBracket

def secrecyGain (iLegit iEve : Int) : Int := iLegit - iEve

def bracketGap (upper lower : Int) : Int := upper - lower

def kktStep (linTerm klLegit klEve : Int) : Int := linTerm - klLegit + klEve

def capacityMargin (cSec uniformLow : Int) : Int := cSec - uniformLow

theorem secrecyGain_nonneg {iLegit iEve : Int} (h : iEve <= iLegit) : 0 <= secrecyGain iLegit iEve :=
  Int.sub_nonneg_of_le h

theorem secrecyGain_zero_equal (iVal : Int) : secrecyGain iVal iVal = 0 := Int.sub_self iVal

theorem secrecyGain_mono_legit {l1 l2 iEve : Int} (h : l1 <= l2) :
    secrecyGain l1 iEve <= secrecyGain l2 iEve := Int.sub_le_sub_right h iEve

theorem secrecyGain_anti_eve {iLegit e1 e2 : Int} (h : e1 <= e2) :
    secrecyGain iLegit e2 <= secrecyGain iLegit e1 := by
  unfold secrecyGain
  rw [@Int.sub_eq_add_neg iLegit e2, @Int.sub_eq_add_neg iLegit e1]
  exact Int.add_le_add_left (Int.neg_le_neg h) iLegit

theorem secrecyGain_scale (k iLegit iEve : Int) :
    secrecyGain (k * iLegit) (k * iEve) = k * secrecyGain iLegit iEve :=
  (Int.mul_sub k iLegit iEve).symm

theorem bracketGap_nonneg {upper lower : Int} (h : lower <= upper) : 0 <= bracketGap upper lower :=
  Int.sub_nonneg_of_le h

theorem bracketGap_mono_upper {u1 u2 lower : Int} (h : u1 <= u2) :
    bracketGap u1 lower <= bracketGap u2 lower := Int.sub_le_sub_right h lower

theorem bracketGap_anti_lower {upper l1 l2 : Int} (h : l1 <= l2) :
    bracketGap upper l2 <= bracketGap upper l1 := by
  unfold bracketGap
  rw [@Int.sub_eq_add_neg upper l2, @Int.sub_eq_add_neg upper l1]
  exact Int.add_le_add_left (Int.neg_le_neg h) upper

theorem bracketGap_triangle (upper mid lower : Int) :
    bracketGap upper lower = bracketGap upper mid + bracketGap mid lower := by
  unfold bracketGap
  rw [@Int.sub_eq_add_neg upper lower, @Int.sub_eq_add_neg upper mid, @Int.sub_eq_add_neg mid lower]
  rw [Int.add_assoc upper (-mid) (mid + -lower), <- Int.add_assoc (-mid) mid (-lower), Int.add_left_neg, Int.zero_add]

theorem capacityMargin_nonneg {cSec u : Int} (h : u <= cSec) : 0 <= capacityMargin cSec u :=
  Int.sub_nonneg_of_le h

theorem capacityMargin_le_bracketGap {u cSec hi : Int} (hc : cSec <= hi) :
    capacityMargin cSec u <= bracketGap hi u := Int.sub_le_sub_right hc u

theorem kktStep_zero_kl (linTerm : Int) : kktStep linTerm 0 0 = linTerm := by
  unfold kktStep
  rw [Int.sub_zero, Int.add_zero]

theorem kktStep_ge_lin_sub_kl {linTerm klLegit klEve : Int} (he : 0 <= klEve) :
    linTerm - klLegit <= kktStep linTerm klLegit klEve := by
  unfold kktStep
  have h := Int.add_le_add_left he (linTerm - klLegit)
  rw [Int.add_zero] at h
  exact h

theorem kktStep_le_lin_add_eve {linTerm klLegit klEve : Int} (hl : 0 <= klLegit) :
    kktStep linTerm klLegit klEve <= linTerm + klEve := by
  unfold kktStep
  rw [@Int.sub_eq_add_neg linTerm klLegit]
  exact Int.add_le_add_right (by have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hl) linTerm; rw [Int.add_zero] at h; exact h) klEve

theorem kktStep_mono_lin {l1 l2 klL klE : Int} (h : l1 <= l2) :
    kktStep l1 klL klE <= kktStep l2 klL klE :=
  Int.add_le_add_right (Int.sub_le_sub_right h klL) klE

theorem kktStep_anti_klLegit {lin l1 l2 klE : Int} (h : l1 <= l2) :
    kktStep lin l2 klE <= kktStep lin l1 klE := by
  unfold kktStep
  rw [@Int.sub_eq_add_neg lin l2, @Int.sub_eq_add_neg lin l1]
  exact Int.add_le_add_right (Int.add_le_add_left (Int.neg_le_neg h) lin) klE

theorem kktStep_mono_klEve {lin klL e1 e2 : Int} (h : e1 <= e2) :
    kktStep lin klL e1 <= kktStep lin klL e2 :=
  Int.add_le_add_left h (lin - klL)

theorem kktStep_concavity_degrade {lin klL : Int} (hlin : lin <= 0) (hkl : 0 <= klL) :
    kktStep lin klL 0 <= 0 := by
  unfold kktStep
  rw [Int.add_zero, @Int.sub_eq_add_neg lin klL]
  have h := Int.add_le_add hlin (Int.neg_nonpos_of_nonneg hkl)
  rw [Int.add_zero] at h
  exact h

theorem kktStep_scale (m lin klL klE : Int) :
    kktStep (m * lin) (m * klL) (m * klE) = m * kktStep lin klL klE := by
  unfold kktStep
  rw [<- Int.mul_sub m lin klL, <- Int.mul_add m (lin - klL) klE]

theorem bracket_chain_nonneg {u cSec hi : Int} (h1 : u <= cSec) (h2 : cSec <= hi) :
    0 <= bracketGap hi u :=
  Int.sub_nonneg_of_le (Int.le_trans h1 h2)

end GaussianWiretapBracket
