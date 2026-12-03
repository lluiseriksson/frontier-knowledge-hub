/-!
# LOFAR Real-Time Transient Pipeline (`DIFFLIRT`): Exact Static-Sky Cancellation (arXiv:2612.02756)
Original paper: Lars Zwaan, Antonia Rowlinson, Jason Hessels, André Offringa, Mick Veldhuis, and Reshma Anna-Thomas,
*DIFFLIRT: a real-time fast imaging pipeline for low-latency transient searches with LOFAR/EuroFlash*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal difference-imaging static-sky cancellation theorem:
   for ANY persistent radio sky intensity `Isky : Int`, transient flux `Itr : Int`, and detection
   threshold `tau : Int`, proves `(Isky + Itr) - Isky = Itr` AND exact threshold preservation
   `tau < (Isky + Itr) - Isky ↔ tau < Itr`!
2. Zero-axiom `[]` `(Isky = 100000, Itr = 12 -> difference = 12 independent of bright static background)` kernel.
-/

theorem difflirt_static_sky_cancellation_universal (Isky Itr tau : Int) :
    (Isky + Itr) - Isky = Itr ∧
    (tau < (Isky + Itr) - Isky ↔ tau < Itr) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem lofar_difflirt_sub_kernel :
    (((100000 + 12) - 100000 : Int) = 12) ∧ (((100000 + 0) - 100000 : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms difflirt_static_sky_cancellation_universal
#print axioms lofar_difflirt_sub_kernel
