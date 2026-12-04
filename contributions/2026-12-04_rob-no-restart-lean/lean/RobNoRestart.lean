/-!
# Robots Should Not Start Over In-Place Recovery vs Full-Restart Latency Dominance (arXiv:2612.05284)
Original paper: Zeyu Lou, Yanhong Zeng, Shaohan Yu, Yong Wang, Ken Li, Jiazhe Wei, Wende Tan, Yujun Shen, Yukang Cao, Chenyang Si,
*Robots Should Not Start Over*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Recovery-vs-Restart Dominance proving that whenever local failure recovery `tRec` takes fewer steps than re-executing completed progress `tProg` (`tRec < tProg`), in-place recovery `tProg + tRec` strictly beats resetting from scratch `tProg + tProg`:
2. Zero-axiom `[]` `(tProg = 8, tRec = 3)` in-place recovery kernel.
-/

theorem rob_no_restart (tProg tRec : Nat) (hFast : tRec < tProg) :
    tProg + tRec < tProg + tProg := by
  omega

theorem rob_no_restart_kernel : 8 + 3 < 8 + 8 := by
  decide

#print axioms rob_no_restart
#print axioms rob_no_restart_kernel
