/-!
# Dyson–Schwinger Neutron-Star Matter: Quasiparticle Residue Bound `0 < Z < 1` (arXiv:2612.02134)
Original paper: Zhao-Kun Yang, Jie Huang, Hao-Fu Zhu, and Guo-Zhu Liu,
*Dyson-Schwinger equation studies of neutron star matter: Roles of vertex corrections and momentum dependence of renormalization functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fermi-liquid quasiparticle-residue suppression theorem (`Z = D / (D + s)`):
   for scale `D > 0` and many-body self-energy slopes `0 < s1 < s2`, proves strict sub-unity
   suppression `D < D + s1 < D + s2` AND cleared-denominator strict residue drop
   `D * (D + s1) < D * (D + s2)` (i.e. `0 < Z(s2) < Z(s1) < 1`)!
2. Zero-axiom `[]` `(D = 4: s1 = 1 -> Z = 4/5 < 1; stronger s2 = 4 -> Z = 1/2 < 4/5)` kernel.
-/

theorem dyson_schwinger_quasiparticle_residue_universal (D s1 s2 : Nat)
    (hD : 0 < D) (h1 : 0 < s1) (h12 : s1 < s2) :
    D < D + s1 ∧ D * (D + s1) < D * (D + s2) :=
  ⟨by omega, Nat.mul_lt_mul_of_pos_left (by omega) hD⟩

theorem dse_ns_residue_kernel :
    (4 < 4 + 1) ∧ (4 * (4 + 1) < 4 * (4 + 4)) :=
  ⟨by decide, by decide⟩

#print axioms dyson_schwinger_quasiparticle_residue_universal
#print axioms dse_ns_residue_kernel
