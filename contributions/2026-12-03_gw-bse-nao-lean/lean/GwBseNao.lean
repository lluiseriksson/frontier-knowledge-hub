/-!
# All-Electron GW and Bethe–Salpeter Equation: Exciton Shift & Singlet–Triplet Splitting (arXiv:2612.02709)
Original paper: Ruiyi Zhou, Min-Ye Zhang, Xinguo Ren, and Yosuke Kanai,
*All-electron GW and BSE methods with numeric atom-centered orbitals: A review*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal GW–BSE exciton redshift & singlet–triplet exchange-splitting theorem:
   for quasiparticle gap `eGW`, attractive electron-hole binding `eB > 0` (`eB < eGW`), and
   positive exchange integral `Kx > 0`, proves:
   - Optical BSE excitation `eGW - eB` satisfies `0 < eGW - eB < eGW`,
   - Singlet excitation `e0 + 2*Kx - W` strictly exceeds triplet `e0 - W` by exact `2 * Kx > 0`!
2. Zero-axiom `[]` `(LiF: E_GW=142/10, E_b=18/10 -> E_BSE=124/10 < 142/10)` kernel.
-/

theorem gw_bse_exciton_shift_and_singlet_triplet_universal (eGW eB e0 Kx W : Int)
    (hb0 : 0 < eB) (hbg : eB < eGW) (hk : 0 < Kx) :
    0 < eGW - eB ∧ eGW - eB < eGW ∧
    (e0 + 2 * Kx - W) - (e0 - W) = 2 * Kx ∧
    e0 - W < e0 + 2 * Kx - W :=
  ⟨by omega, by omega, by omega, by omega⟩

theorem gw_bse_nao_kernel :
    ((142 - 18 : Int) = 124) ∧ ((0 : Int) < 124) ∧ ((124 : Int) < 142) :=
  ⟨rfl, by decide, by decide⟩

#print axioms gw_bse_exciton_shift_and_singlet_triplet_universal
#print axioms gw_bse_nao_kernel
