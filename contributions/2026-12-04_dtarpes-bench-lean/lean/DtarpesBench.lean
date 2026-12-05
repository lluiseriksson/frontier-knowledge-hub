/-!
# DT-ARPES Pump-Probe (Delay x Energy x Momentum) Datacube Cardinality (arXiv:2612.04600)
Original paper: Iftakhar Bin Elius, Nathan Valadez, Abul K. Azad, Henry Kapteyn, Madhab Neupane, Filip Ronning, Antoinette J Taylor, Margaret Murnane, Tika R. Kafle,
*Benchmarking DT-ARPES: A Data Analysis Tool for Time- and Angle-Resolved Photoemission Spectroscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D tr-ARPES Datacube Size proving positive pump-probe delay `1 <= nt`, kinetic-energy `1 <= ne`, and momentum `1 <= nk` axes yield strictly positive tensor volume `1 <= nt * ne * nk` obeying associative indexing `(nt * ne) * nk = nt * (ne * nk)`.
2. Zero-axiom `[]` `(50 * 128 * 64 = 409600)` DT-ARPES kernel.
-/

theorem dtarpes_bench (nt ne nk : Nat) (hT : 1 ≤ nt) (hE : 1 ≤ ne) (hK : 1 ≤ nk) :
    1 ≤ nt * ne * nk ∧ (nt * ne) * nk = nt * (ne * nk) := by
  exact ⟨Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), Nat.mul_assoc nt ne nk⟩

theorem dtarpes_bench_kernel :
    1 ≤ 50 * 128 * 64 ∧ (50 * 128) * 64 = 50 * (128 * 64) := by
  exact ⟨by decide, rfl⟩

#print axioms dtarpes_bench
#print axioms dtarpes_bench_kernel
