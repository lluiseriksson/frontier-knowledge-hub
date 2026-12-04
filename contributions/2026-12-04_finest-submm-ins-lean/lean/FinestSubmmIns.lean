/-!
# FINEST Submillimeter Robotic Insertion Peg-Hole Clearance Feasibility Bound (arXiv:2612.04960)
Original paper: Pengwei Zhang, Weigang Xue, Shangxuan Zhang, Kailin Lyu, Mengyang Li, Yongwei Zhang, Yongen Zhao, Yiman Li, Jiazhe Wei, Xinpan Meng, Zhenghua Ma, Fang Deng, Hao Sun, Ce Hao, Long Cheng,
*FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Submillimeter Clearance Feasibility proving that when peg diameter `dPeg` plus diametral clearance `clr` equals hole diameter `dHole` and force-guided lateral error satisfies `eLat <= clr`, insertion remains collision-free `dPeg + eLat <= dHole`:
2. Zero-axiom `[]` `(950 um, 1000 um, 50 um, 30 um)` FINEST insertion kernel.
-/

theorem finest_submm_ins (dPeg clr dHole eLat : Nat)
    (hClr : dPeg + clr = dHole) (hErr : eLat ≤ clr) :
    dPeg + eLat ≤ dHole := by
  omega

theorem finest_submm_kernel : 950 + 30 ≤ 1000 := by
  decide

#print axioms finest_submm_ins
#print axioms finest_submm_kernel
