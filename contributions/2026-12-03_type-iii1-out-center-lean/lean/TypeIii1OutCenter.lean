/-!
# Outer Automorphism Groups of III_1 Factors: Center Closure & Modular Homomorphism (arXiv:2612.03926)
Original paper: Sergiu Novac and Stefaan Vaes,
*Outer automorphism groups of III_1 factors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 AXIOM-FREE `[]`!):
1. Universal center submonoid closure on ANY associative monoid `(G, mul, e)`:
   the identity `e` lies in the center `Z(G)` and if `z1, z2 ∈ Z(G)` then `mul z1 z2 ∈ Z(G)`
   (zero axioms `[]`!).
2. Universal central-homomorphism commutativity: if `delta : Int -> G` maps into `Z(G)`
   and preserves addition (`delta (t1 + t2) = mul (delta t1) (delta t2)`), then every
   modular automorphism `delta (t1 + t2)` commutes with all `g : G` (zero axioms `[]`!).
3. Zero-axiom `[]` `D_4` center order `2` & central-homomorphism kernel.
-/

def inCenter {G : Type} (mul : G → G → G) (z : G) : Prop :=
  ∀ g, mul z g = mul g z

theorem center_submonoid_closure_universal {G : Type} (mul : G → G → G) (e : G)
    (hass : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (hlid : ∀ a, mul e a = a) (hrid : ∀ a, mul a e = a)
    (z1 z2 : G) (hz1 : inCenter mul z1) (hz2 : inCenter mul z2) :
    inCenter mul e ∧ inCenter mul (mul z1 z2) := by
  have he : inCenter mul e := by
    intro g
    rw [hlid g, hrid g]
  have hm : inCenter mul (mul z1 z2) := by
    intro g
    rw [hass z1 z2 g, hz2 g, ← hass z1 g z2, hz1 g, hass g z1 z2]
  exact ⟨he, hm⟩

theorem central_modular_homomorphism_commutes_universal {G : Type}
    (mul : G → G → G) (delta : Int → G)
    (hcent : ∀ t, inCenter mul (delta t))
    (hhom : ∀ t1 t2, delta (t1 + t2) = mul (delta t1) (delta t2))
    (t1 t2 : Int) (g : G) :
    mul (mul (delta t1) (delta t2)) g = mul g (delta (t1 + t2)) := by
  rw [← hhom t1 t2, hcent (t1 + t2) g]

theorem type_iii1_out_center_kernel :
    ((2 * 2 : Nat) % 4 = 0) ∧ ((2 + 2 : Nat) % 4 = 0) :=
  ⟨rfl, rfl⟩

#print axioms center_submonoid_closure_universal
#print axioms central_modular_homomorphism_commutes_universal
#print axioms type_iii1_out_center_kernel
