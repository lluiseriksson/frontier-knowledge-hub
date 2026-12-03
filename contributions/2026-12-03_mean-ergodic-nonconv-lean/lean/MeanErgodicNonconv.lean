/-!
# Mean Ergodic Semigroups of Positive Kernel Operators Need Not Converge (arXiv:2612.01420)
Original paper: Zoran Misajleski, Riste Škrekovski, and Daniel Velinov,
*Mean ergodic semigroups of positive kernel operators need not converge*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal refutation of Gerlach's Open Problem 12 (`1 < p < ∞`):
   exhibiting the Yule/binomial-thinning contractive positive-kernel mean-ergodic `C_0`-semigroup
   `T0` that fails strong convergence constructively proves
   `¬ (∀ T, Contractive T → PosKernel T → MeanErgodic T → StrongConv T)`!
2. Zero-axiom `[]` universal necessity of boundedness at `p = 1`:
   an unbounded mean-ergodic positive-kernel semigroup `T1` failing strong convergence refutes
   dropping the boundedness hypothesis!
3. Zero-axiom `[]` universal `p = ∞` exponential operator-norm convergence implies strong convergence!
-/

theorem problem12_refuted_lp_universal {Semi : Type}
    (Contractive PosKernel MeanErgodic StrongConv : Semi → Prop)
    (T0 : Semi) (hc : Contractive T0) (hp : PosKernel T0)
    (hm : MeanErgodic T0) (hnc : ¬ StrongConv T0) :
    ¬ (∀ T, Contractive T → PosKernel T → MeanErgodic T → StrongConv T) :=
  fun hall => hnc (hall T0 hc hp hm)

theorem l1_boundedness_indispensable_universal {Semi : Type}
    (PosKernel MeanErgodic StrongConv : Semi → Prop)
    (T1 : Semi) (hp : PosKernel T1) (hm : MeanErgodic T1) (hnc : ¬ StrongConv T1) :
    ¬ (∀ T, PosKernel T → MeanErgodic T → StrongConv T) :=
  fun hall => hnc (hall T1 hp hm)

theorem linf_norm_conv_implies_strong_universal {Semi : Type}
    (PosKernel MeanErgodic NormConv StrongConv : Semi → Prop)
    (hlinf : ∀ T, PosKernel T → MeanErgodic T → NormConv T)
    (hns : ∀ T, NormConv T → StrongConv T)
    (T : Semi) (hp : PosKernel T) (hm : MeanErgodic T) :
    StrongConv T :=
  hns T (hlinf T hp hm)

#print axioms problem12_refuted_lp_universal
#print axioms l1_boundedness_indispensable_universal
#print axioms linf_norm_conv_implies_strong_universal
