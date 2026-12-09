/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11060
  Su et al. — Object-Level Scanpath Latent Residual Matching & Contraction Laws
  (20 theorems, Init-only).
-/

namespace ScanpathLatentResMatch

def latentDiff (ft f : Int) : Int := ft - f

def latentMatch (ft f gam : Int) : Int := ft + gam * latentDiff ft f

def latentPostErr (ft f gam : Int) : Int := latentMatch ft f gam - f

theorem latent_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem latentPostErr_factored (ft f gam : Int) :
    latentPostErr ft f gam = (1 + gam) * latentDiff ft f := by
  unfold latentPostErr latentMatch latentDiff
  rw [Int.add_mul 1 gam (ft - f), Int.one_mul]
  rw [@Int.sub_eq_add_neg (ft + gam * (ft - f)) f, Int.add_comm ft (gam * (ft - f))]
  rw [Int.add_assoc (gam * (ft - f)) ft (-f), Int.add_comm (gam * (ft - f)) (ft + -f)]
  rw [<- @Int.sub_eq_add_neg ft f]

theorem latentMatch_exact_neg_one (ft f : Int) : latentMatch ft f (-1) = f := by
  have hp := latentPostErr_factored ft f (-1)
  have h0 : (1 : Int) + -1 = 0 := Int.add_right_neg 1
  rw [h0, Int.zero_mul] at hp
  unfold latentPostErr at hp
  have h1 := congrArg (fun z => z + f) hp
  rw [Int.zero_add, Int.sub_add_cancel] at h1
  exact h1

theorem latentMatch_zero_gam (ft f : Int) : latentMatch ft f 0 = ft := by
  unfold latentMatch
  rw [Int.zero_mul, Int.add_zero]

theorem latentMatch_fixed (f gam : Int) : latentMatch f f gam = f := by
  unfold latentMatch latentDiff
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem latentPostErr_fixed (f gam : Int) : latentPostErr f f gam = 0 := by
  rw [latentPostErr_factored]
  unfold latentDiff
  rw [Int.sub_self, Int.mul_zero]

theorem latentPostErr_sq (ft f gam : Int) :
    latentPostErr ft f gam * latentPostErr ft f gam =
      ((1 + gam) * (1 + gam)) * (latentDiff ft f * latentDiff ft f) := by
  rw [latentPostErr_factored]
  rw [Int.mul_assoc (1 + gam) (latentDiff ft f) ((1 + gam) * latentDiff ft f)]
  rw [Int.mul_comm (latentDiff ft f) ((1 + gam) * latentDiff ft f)]
  rw [Int.mul_assoc (1 + gam) (latentDiff ft f) (latentDiff ft f)]
  rw [<- Int.mul_assoc (1 + gam) (1 + gam) (latentDiff ft f * latentDiff ft f)]

theorem latentMatch_step_gam (ft f g1 g2 : Int) :
    latentMatch ft f g2 - latentMatch ft f g1 = (g2 - g1) * latentDiff ft f := by
  unfold latentMatch
  rw [@Int.sub_eq_add_neg (ft + g2 * latentDiff ft f) (ft + g1 * latentDiff ft f), @Int.neg_add ft _]
  rw [Int.add_comm ft (g2 * latentDiff ft f), Int.add_assoc (g2 * latentDiff ft f) ft _]
  rw [<- Int.add_assoc ft (-ft) _, Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (g2 * latentDiff ft f) (g1 * latentDiff ft f), Int.sub_mul g2 g1 (latentDiff ft f)]

theorem latentMatch_shift (ft f gam s : Int) :
    latentMatch (ft + s) (f + s) gam = latentMatch ft f gam + s := by
  unfold latentMatch latentDiff
  have h1 : (ft + s) - (f + s) = ft - f := by
    rw [@Int.sub_eq_add_neg (ft + s) (f + s), @Int.neg_add f s]
    rw [Int.add_assoc ft s (-f + -s), Int.add_comm (-f) (-s), <- Int.add_assoc s (-s) (-f)]
    rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg ft f]
  rw [h1, Int.add_assoc ft s (gam * (ft - f)), Int.add_comm s (gam * (ft - f))]
  rw [<- Int.add_assoc ft (gam * (ft - f)) s]

theorem latentMatch_scale (k ft f gam : Int) :
    latentMatch (k * ft) (k * f) gam = k * latentMatch ft f gam := by
  unfold latentMatch latentDiff
  rw [<- Int.mul_sub k ft f, <- Int.mul_assoc gam k (ft - f), Int.mul_comm gam k]
  rw [Int.mul_assoc k gam (ft - f), <- Int.mul_add k ft (gam * (ft - f))]

theorem latentMatch_neg (ft f gam : Int) :
    latentMatch (-ft) (-f) gam = -(latentMatch ft f gam) := by
  unfold latentMatch latentDiff
  have h1 : -ft - -f = -(ft - f) := by
    rw [@Int.sub_eq_add_neg (-ft) (-f), Int.neg_neg, @Int.sub_eq_add_neg ft f, @Int.neg_add ft (-f), Int.neg_neg]
  rw [h1, Int.mul_neg gam (ft - f), <- @Int.neg_add ft (gam * (ft - f))]

theorem latentDiff_antisymm (ft f : Int) : latentDiff f ft = -(latentDiff ft f) := by
  unfold latentDiff
  rw [@Int.neg_sub ft f]

theorem latentDiff_triangle (a b c : Int) : latentDiff a b + latentDiff b c = latentDiff a c := by
  unfold latentDiff
  rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg b c, Int.add_comm a (-b)]
  rw [Int.add_assoc (-b) a (b + -c), Int.add_comm a (b + -c), Int.add_assoc b (-c) a]
  rw [<- Int.add_assoc (-b) b (-c + a), Int.add_left_neg, Int.zero_add, Int.add_comm (-c) a]
  rw [<- @Int.sub_eq_add_neg a c]

theorem latentMatch_add (ft1 f1 ft2 f2 gam : Int) :
    latentMatch (ft1 + ft2) (f1 + f2) gam = latentMatch ft1 f1 gam + latentMatch ft2 f2 gam := by
  unfold latentMatch latentDiff
  rw [@Int.sub_eq_add_neg (ft1 + ft2) (f1 + f2), @Int.neg_add f1 f2]
  rw [Int.add_assoc ft1 ft2 (-f1 + -f2), Int.add_comm ft2 (-f1 + -f2)]
  rw [Int.add_assoc (-f1) (-f2) ft2, Int.add_comm (-f2) ft2, <- Int.add_assoc ft1 (-f1) (ft2 + -f2)]
  rw [<- @Int.sub_eq_add_neg ft1 f1, <- @Int.sub_eq_add_neg ft2 f2, Int.mul_add gam (ft1 - f1) (ft2 - f2)]
  rw [Int.add_assoc ft1 ft2 (gam * (ft1 - f1) + gam * (ft2 - f2)), Int.add_comm ft2 _]
  rw [Int.add_assoc (gam * (ft1 - f1)) (gam * (ft2 - f2)) ft2, Int.add_comm (gam * (ft2 - f2)) ft2]
  rw [<- Int.add_assoc ft1 (gam * (ft1 - f1)) (ft2 + gam * (ft2 - f2))]

theorem latentPostErr_nonneg {ft f gam : Int} (hf : f <= ft) (hg : -1 <= gam) :
    0 <= latentPostErr ft f gam := by
  rw [latentPostErr_factored]
  have h1 : 0 <= 1 + gam := by
    have t := Int.add_le_add_left hg 1
    rw [Int.add_right_neg] at t
    exact t
  exact Int.mul_nonneg h1 (Int.sub_nonneg_of_le hf)

theorem latentMatch_ge_target {ft f gam : Int} (hf : f <= ft) (hg : -1 <= gam) :
    f <= latentMatch ft f gam :=
  Int.le_of_sub_nonneg (latentPostErr_nonneg hf hg)

theorem latentMatch_mono_gam {ft f g1 g2 : Int} (hf : f <= ft) (hg : g1 <= g2) :
    latentMatch ft f g1 <= latentMatch ft f g2 := by
  apply Int.le_of_sub_nonneg
  rw [latentMatch_step_gam]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hg) (Int.sub_nonneg_of_le hf)

theorem latentMatch_twice (ft f gam : Int) :
    latentPostErr (latentMatch ft f gam) f gam = (1 + gam) * latentPostErr ft f gam := by
  rw [latentPostErr_factored (latentMatch ft f gam) f gam]
  rfl

theorem latentPostErr_zero_gam (ft f : Int) : latentPostErr ft f 0 = latentDiff ft f := by
  rw [latentPostErr_factored, Int.add_zero, Int.one_mul]

theorem latentDiff_nonneg_of_le {ft f : Int} (h : f <= ft) : 0 <= latentDiff ft f :=
  Int.sub_nonneg_of_le h

end ScanpathLatentResMatch
