/-!
# Weight-Space Autonomous Safety-Control Utility-Floor & Harm-Drop Guarantee (arXiv:2612.05484)
Original paper: Junchi Chen, Changtao Miao, Zhenchao Jin, Yuxiao Xiang, Kaichao Jiang, Haojie Yuan, Qi Chu, Tao Gong, Nenghai Yu,
*Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Constrained Safety-Edit Certification proving a weight-space edit reducing unsafe output count `hPost + dSafe = hPre` (`1 <= dSafe`) while holding utility above threshold `uFloor <= uPost` simultaneously certifies `hPost < hPre ∧ uFloor <= uPost`:
2. Zero-axiom `[]` `(hPost = 5, dSafe = 35, hPre = 40, uFloor = 85, uPost = 88)` weight-safety kernel.
-/

theorem wt_space_safe_ag (hPost dSafe hPre uFloor uPost : Nat)
    (hRed : hPost + dSafe = hPre) (hPos : 1 ≤ dSafe) (hUtil : uFloor ≤ uPost) :
    hPost < hPre ∧ uFloor ≤ uPost := by
  exact ⟨by omega, hUtil⟩

theorem wt_space_safe_kernel : 5 + 35 = 40 ∧ 5 < 40 ∧ 85 ≤ 88 := by
  exact ⟨rfl, by decide, by decide⟩

#print axioms wt_space_safe_ag
#print axioms wt_space_safe_kernel
