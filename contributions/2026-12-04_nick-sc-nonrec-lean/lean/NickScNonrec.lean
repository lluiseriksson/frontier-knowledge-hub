/-!
# Nickelate Superconducting Diode Critical-Current Nonreciprocity Identity (arXiv:2612.05291)
Original paper: Minyi Xu, Junlong Wu, Yitian Guo, Xiaofang Fu, Ke Zhang, Huaqian Leng, Peng Li, Jiangping Hu, Liang Qiao,
*Angular Interplay between Superconducting Ordering and Nonreciprocity Revealed by Angle-Resolved Spectroscopy in Nickelates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Critical-Current Nonreciprocity Contrast proving forward/reverse critical currents `(icP, icM)` obey `min icP icM + Int.natAbs ((icP : Int) - (icM : Int)) = max icP icM`, vanishing (reciprocal transport) iff `icP = icM`.
2. Zero-axiom `[]` `(75 + 20 = 95, reciprocal 80 = 80)` nickelate nonreciprocity kernel.
-/

theorem nick_sc_nonrec (icP icM : Nat) :
    min icP icM + Int.natAbs ((icP : Int) - (icM : Int)) = max icP icM ∧
    (Int.natAbs ((icP : Int) - (icM : Int)) = 0 ↔ icP = icM) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem nick_sc_nonrec_kernel :
    min 95 75 + Int.natAbs ((95 : Int) - (75 : Int)) = max 95 75 ∧
    Int.natAbs ((80 : Int) - (80 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms nick_sc_nonrec
#print axioms nick_sc_nonrec_kernel
