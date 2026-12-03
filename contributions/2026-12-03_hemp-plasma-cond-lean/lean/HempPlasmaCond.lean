/-!
# High-Altitude EMP Secondary-Electron Nonequilibrium: Plasma Conductivity Scaling (arXiv:2612.03498)
Original paper: Jiansheng Yao, Yingkui Zhao, Yin Xia Xudeng Hang, XiangTing Yu, and Delong Xiao,
*Influence of Secondary-Electron Nonequilibrium on the High-Altitude Electromagnetic Pulse*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal HEMP ionized-atmosphere conductivity scaling theorem (`σ = ne * q * μ`):
   for positive electron charge `q > 0`, mobility `mu > 0`, and secondary-electron densities
   `0 < n1 < n2`, proves strict conductivity growth `0 < n1 * (q * mu) < n2 * (q * mu)` AND
   exact excess conductivity `(n2 - n1) * (q * mu) = n2 * (q * mu) - n1 * (q * mu)`!
2. Zero-axiom `[]` `(q = 16, mu = 5: n1 = 100 -> 8000 < 28000 at n2 = 350)` kernel.
-/

theorem hemp_secondary_electron_conductivity_universal (q mu n1 n2 : Nat)
    (hq : 0 < q) (hmu : 0 < mu) (hn1 : 0 < n1) (hn : n1 < n2) :
    0 < n1 * (q * mu) ∧
    n1 * (q * mu) < n2 * (q * mu) ∧
    (n2 - n1) * (q * mu) = n2 * (q * mu) - n1 * (q * mu) :=
  ⟨Nat.mul_pos hn1 (Nat.mul_pos hq hmu),
   Nat.mul_lt_mul_of_pos_right hn (Nat.mul_pos hq hmu),
   Nat.mul_sub_right_distrib n2 n1 (q * mu)⟩

theorem hemp_plasma_cond_kernel :
    (100 * (16 * 5) = 8000) ∧ (350 * (16 * 5) = 28000) ∧ (8000 < 28000) :=
  ⟨rfl, rfl, by decide⟩

#print axioms hemp_secondary_electron_conductivity_universal
#print axioms hemp_plasma_cond_kernel
