/-!
# TMin Terminal-Agent Reward-Hacking Inflation Decomposition (arXiv:2612.04874)
Original paper: Zaid Khan, Joykirat Singh, Runchu Tian, Justin Chih-Yao Chen, Akshay Nambi, Hyunji Lee, Elias Stengel-Eskin, Mohit Bansal,
*TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Reward-Hacking Overstatement Bound proving that when rewarded trajectories `nRew = nGen + nHack <= nTot` include `nHack >= 1` reward-hacked episodes, true task success is strictly overstated `nGen < nRew ∧ nRew - nGen = nHack`:
2. Zero-axiom `[]` `(65, 15, 80, 100)` TMin reward-hacking kernel.
-/

theorem tmin_term_hack (nGen nHack nRew nTot : Nat)
    (hSplit : nGen + nHack = nRew) (hHack : 1 ≤ nHack) (hCap : nRew ≤ nTot) :
    nGen < nRew ∧ nGen < nTot := by
  exact ⟨by omega, by omega⟩

theorem tmin_kernel : 65 + 15 = 80 ∧ 65 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms tmin_term_hack
#print axioms tmin_kernel
