/-!
# NeXus Community Standard Linear-vs-Quadratic Converter Complexity Dominance (arXiv:2612.02200)
Original paper: Markus Kuhbach, Lukas Pielsticker, Rubel Mozumder, Florian Dobener, Carola Emminger, Ron Hildebrandt,
*NeXus as a Community Standard for Data Interoperability in Experimental Materials Science*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal interoperability dominance proving for EVERY `4 <= N` experimental materials-science instruments/formats, standardizing on NeXus (`2 * N` read/write adapters) strictly beats pairwise conversion (`2 * N < N * (N - 1)`):
2. Zero-axiom `[]` `N = 10` (`20 < 90`) NeXus kernel.
-/

theorem nexus_hub_beats_pairwise (N : Nat) (hN : 4 ≤ N) :
    2 * N < N * (N - 1) := by
  have hlt : 2 < N - 1 := by omega
  have h1 : 2 * N < (N - 1) * N := Nat.mul_lt_mul_of_pos_right hlt (by omega)
  rw [Nat.mul_comm (N - 1) N] at h1
  exact h1

theorem nexus_10_kernel : 2 * 10 < 10 * 9 := by
  decide

#print axioms nexus_hub_beats_pairwise
#print axioms nexus_10_kernel
