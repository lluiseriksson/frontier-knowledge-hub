/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11352
  Longo & Palumbo — Charged-Sector Modular Hamiltonian & Clock Constraint
  (20 theorems, Init-only).
-/

namespace ChargedSectorModularOffset

def modBetaK (logD logDr mu : Int) : Int := logD - logDr + mu

def wdwSum (hc hs : Int) : Int := hc + hs

def conjNeg (k : Int) : Int := -k

theorem modBetaK_sum_conj (logD logDr mu : Int) :
    modBetaK logD logDr mu + conjNeg (modBetaK logD logDr mu) = 0 :=
  Int.add_right_neg _

theorem conjNeg_invol (k : Int) : conjNeg (conjNeg k) = k := Int.neg_neg k

theorem conjNeg_zero : conjNeg 0 = 0 := Int.neg_zero

theorem conjNeg_add (a b : Int) : conjNeg (a + b) = conjNeg a + conjNeg b :=
  @Int.neg_add a b

theorem conjNeg_anti {a b : Int} (h : a <= b) : conjNeg b <= conjNeg a :=
  Int.neg_le_neg h

theorem modBetaK_trivial_sector (mu : Int) : modBetaK 0 0 mu = mu := by
  unfold modBetaK
  rw [Int.sub_self, Int.zero_add]

theorem modBetaK_zero_offset (logD logDr : Int) :
    modBetaK logD logDr 0 = logD - logDr := Int.add_zero _

theorem modBetaK_equal_dims (d mu : Int) : modBetaK d d mu = mu := by
  unfold modBetaK
  rw [Int.sub_self, Int.zero_add]

theorem modBetaK_nonneg {logD logDr mu : Int} (hd : logDr <= logD) (hm : 0 <= mu) :
    0 <= modBetaK logD logDr mu :=
  Int.add_nonneg (Int.sub_nonneg_of_le hd) hm

theorem modBetaK_mono_dim {d1 d2 logDr mu : Int} (hd : d1 <= d2) :
    modBetaK d1 logDr mu <= modBetaK d2 logDr mu :=
  Int.add_le_add_right (Int.sub_le_sub_right hd logDr) mu

theorem modBetaK_anti_div {logD r1 r2 mu : Int} (hr : r1 <= r2) :
    modBetaK logD r2 mu <= modBetaK logD r1 mu :=
  Int.add_le_add_right (Int.sub_le_sub_left hr logD) mu

theorem modBetaK_mono_mu {logD logDr m1 m2 : Int} (hm : m1 <= m2) :
    modBetaK logD logDr m1 <= modBetaK logD logDr m2 :=
  Int.add_le_add_left hm (logD - logDr)

theorem wdwSum_comm (hc hs : Int) : wdwSum hc hs = wdwSum hs hc := Int.add_comm hc hs

theorem wdwSum_physical (h : Int) : wdwSum h (-h) = 0 := Int.add_right_neg h

theorem wdwSum_zero_clock (hs : Int) : wdwSum 0 hs = hs := Int.zero_add hs

theorem wdwSum_zero_sys (hc : Int) : wdwSum hc 0 = hc := Int.add_zero hc

theorem wdwSum_add (h1c h1s h2c h2s : Int) :
    wdwSum h1c h1s + wdwSum h2c h2s = wdwSum (h1c + h2c) (h1s + h2s) := by
  unfold wdwSum
  rw [Int.add_assoc h1c h1s (h2c + h2s), Int.add_comm h1s (h2c + h2s)]
  rw [Int.add_assoc h2c h2s h1s, Int.add_comm h2s h1s, <- Int.add_assoc h1c h2c (h1s + h2s)]

theorem modBetaK_sample : modBetaK 5 2 3 = 6 := rfl

theorem wdwSum_sample : wdwSum 7 (-7) = 0 := rfl

theorem conjNeg_sample : conjNeg 6 = -6 := rfl

end ChargedSectorModularOffset
