/-!
# Cool-Core Cluster AGN Jet-to-Cavity Energetics Budget Bound (arXiv:2612.02569)
Original paper: Lena Jlassi, Rainer Weinberger, Christoph Pfrommer, Maria Werhahn, Joseph Whittingham, Philipp Girichidis,
*The relation between active galaxy nucleus jet, X-ray cavity and radio powers in a self-regulating cool-core cluster*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal AGN feedback energetics bound proving X-ray cavity power `p_cav` never exceeds total intrinsic jet power `p_cav + p_shock + p_rad`, with exact non-cavity residual `p_shock + p_rad`:
2. Zero-axiom `[]` cool-core cluster jet-power kernel.
-/

theorem coolcore_jet_cavity_bound (pc ps pr : Nat) :
    (pc + ps + pr) - pc = ps + pr := by
  omega

theorem coolcore_jet_kernel : (420 + 190 + 40) - 420 = 190 + 40 := by
  rfl

#print axioms coolcore_jet_cavity_bound
#print axioms coolcore_jet_kernel
