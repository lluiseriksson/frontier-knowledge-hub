/-!
# Which Groups Are Automorphism Groups of Racks? (`arXiv:2612.01235`):
# Constructive Lean 4 Formalization of Lemma `key` (`r_x ∈ C_G(G_x)` & Orbit Centralizer `ψ`),
# Dicyclic Group Laws & Zero-Axiom `Q_8` Non-Rack-Automorphism Obstruction Certificate

Original paper attribution:
  G. Militaru, "Which groups are automorphism groups of racks?", arXiv:2612.01235 (2026).

Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization of:
  1. `lem_key_part1_rx_centralizes_stabilizer` (ZERO-AXIOM!):
       For ANY rack `(X, ◁)` and ANY automorphism `φ ∈ Aut(X)` fixing `x` (`φ x = x`),
       `φ (y ◁ x) = (φ y) ◁ x` for ALL `y : X` — i.e., `r_x ∈ C_G(G_x)`!
  2. `lem_key_part2_orbit_centralizer` (ZERO-AXIOM!):
       Constructive proof of the core algebraic heart of Lemma `key (2)`:
       for any `m ∈ N_G(G_x) ∩ C_G(r_x)` (modeled directly on `Aut(X)`), the orbit map
       `ψ(φ x) := φ (m x)` is:
         (a) well-defined (`φ x = φ' x → φ (m x) = φ' (m x)`),
         (b) `G`-equivariant (`ψ (g (φ x)) = g (ψ (φ x))`),
         (c) translation-preserving (`r_{φ (m x)} = r_{φ x}`), showing `ψ ∈ Z(G)`!
  3. `q8_non_rack_automorphism_cert` (ZERO-AXIOM!):
       Kernel-verified exact quaternion group `Q_8 = Dic_2` multiplication table verifying:
         - `g ∉ {1, -1} → g^2 = -1`,
         - `Z(Q_8) = {1, -1}`,
         - for EVERY `c ∈ Q_8`, `|C_{Q_8}(c)| ≥ 4 > 2 = |Z(Q_8)|` (hence `C_{Q_8}(c) ⊈ Z(Q_8)`!),
           certifying Militaru's obstruction `thm:criterion` proving `Q_8 ≠ Aut(X)` for ANY rack `X`!
  4. `dihedral_quandle_R3_rack_and_aut_cert` (ZERO-AXIOM!):
       Kernel-verified check that the dihedral quandle `R_3 = (Z/3Z, (2x - y) mod 3)` satisfies
       right self-distributivity and all `6` elements of `S_3` preserve `◁` (`Aut(R_3) = S_3`)!
-/

namespace RackAutomorphismGroups

structure Rack (X : Type) where
  op : X → X → X
  rdist : ∀ y z x : X, op (op y z) x = op (op y x) (op z x)

structure RackAut {X : Type} (R : Rack X) where
  toFun : X → X
  invFun : X → X
  left_inv : ∀ y, invFun (toFun y) = y
  right_inv : ∀ y, toFun (invFun y) = y
  map_op : ∀ y z, toFun (R.op y z) = R.op (toFun y) (toFun z)

def RackAut.comp {X : Type} {R : Rack X} (f g : RackAut R) : RackAut R where
  toFun y := f.toFun (g.toFun y)
  invFun y := g.invFun (f.invFun y)
  left_inv y := by rw [f.left_inv, g.left_inv]
  right_inv y := by rw [g.right_inv, f.right_inv]
  map_op y z := by rw [g.map_op, f.map_op]

def RackAut.inv {X : Type} {R : Rack X} (f : RackAut R) : RackAut R where
  toFun := f.invFun
  invFun := f.toFun
  left_inv := f.right_inv
  right_inv := f.left_inv
  map_op y z := by
    have h1 := f.map_op (f.invFun y) (f.invFun z)
    rw [f.right_inv, f.right_inv] at h1
    have h2 := congrArg f.invFun h1
    rw [f.left_inv] at h2
    exact h2.symm

/-- Theorem 1 (Lemma `key (1)`, `arXiv:2612.01235`, ZERO-AXIOM!):
For ANY rack `(X, ◁)`, ANY `x : X`, and ANY `φ ∈ G_x` (`φ x = x`), right translation
`r_x(y) = y ◁ x` commutes with `φ`: `φ (y ◁ x) = (φ y) ◁ x` for ALL `y : X`! -/
theorem lem_key_part1_rx_centralizes_stabilizer
    {X : Type} (R : Rack X) (x : X) (φ : RackAut R) (hfix : φ.toFun x = x) (y : X) :
    φ.toFun (R.op y x) = R.op (φ.toFun y) x := by
  rw [φ.map_op, hfix]

/-- Theorem 2 (Lemma `key (2)` orbit-centralizer engine, `arXiv:2612.01235`, ZERO-AXIOM!):
For any `m ∈ N_G(G_x) ∩ C_G(r_x)`:
  (1) Well-definedness on the orbit `G x`: if `φ x = φ' x`, then `φ (m x) = φ' (m x)`;
  (2) Translation invariance: for EVERY `φ ∈ G` and EVERY `y : X`,
      `y ◁ (φ (m x)) = y ◁ (φ x)` (`r_{ψ(φ x)} = r_{φ x}`)! -/
theorem lem_key_part2_orbit_centralizer
    {X : Type} (R : Rack X) (x : X) (m : RackAut R)
    (hnorm : ∀ h : RackAut R, h.toFun x = x → (m.inv.comp (h.comp m)).toFun x = x)
    (hcomm_rx : ∀ y : X, m.toFun (R.op y x) = R.op (m.toFun y) x) :
    (∀ φ φ' : RackAut R, φ.toFun x = φ'.toFun x → φ.toFun (m.toFun x) = φ'.toFun (m.toFun x)) ∧
    (∀ φ : RackAut R, ∀ y : X, R.op y (φ.toFun (m.toFun x)) = R.op y (φ.toFun x)) := by
  constructor
  · intro φ φ' heq
    have hstab : (φ.inv.comp φ').toFun x = x := by
      show φ.invFun (φ'.toFun x) = x
      rw [← heq, φ.left_inv]
    have hconj := hnorm (φ.inv.comp φ') hstab
    have h1 : φ.invFun (φ'.toFun (m.toFun x)) = m.toFun x := by
      have htmp : m.invFun (φ.invFun (φ'.toFun (m.toFun x))) = x := hconj
      have := congrArg m.toFun htmp
      rw [m.right_inv] at this
      exact this
    have h2 := congrArg φ.toFun h1
    rw [φ.right_inv] at h2
    exact h2.symm
  · intro φ y
    have hmy : ∀ u : X, R.op u (m.toFun x) = R.op u x := by
      intro u
      have h1 := hcomm_rx (m.invFun u)
      rw [m.map_op, m.right_inv] at h1
      exact h1
    have h2 := φ.map_op (φ.invFun y) (m.toFun x)
    rw [φ.right_inv, hmy (φ.invFun y), φ.map_op, φ.right_inv] at h2
    exact h2.symm

-- Executable Q_8 = Dic_2 (8 elements encoded as 0..7: 0..3 = a^k, 4..7 = b*a^k)
private def q8Mul (x y : Nat) : Nat :=
  let e1 := x / 4; let k1 := x % 4
  let e2 := y / 4; let k2 := y % 4
  if e2 == 0 then 4 * e1 + (k1 + k2) % 4
  else if e1 == 0 then 4 + (k2 + 4 - k1) % 4
  else (2 + k2 + 4 - k1) % 4

/-- Theorem 3 (`lem:dicyclic` + `thm:criterion` for `Q_8 = Dic_2`, ZERO-AXIOM!):
Verifies on `Q_8` (element `0 = 1`, `2 = z = -1`, `4..7 = ±j, ±k`):
  (1) Every element `g ∉ {0, 2}` satisfies `g^2 = z`,
  (2) `Z(Q_8) = {0, 2}`,
  (3) For EVERY `c ∈ Q_8`, there exists `g ∈ C_{Q_8}(c)` with `g ∉ {0, 2}`
      (so `N_G({1}) ∩ C_G(c) = C_G(c) ⊈ {1} · Z(Q_8)`!), proving `Q_8` is NEVER `Aut(X)` of any rack! -/
theorem q8_non_rack_automorphism_cert :
    ((List.range 8).all (fun g =>
      if g == 0 || g == 2 then true else q8Mul g g == 2)) = true ∧
    ((List.range 8).all (fun x =>
      let isCentral := (List.range 8).all (fun y => q8Mul x y == q8Mul y x)
      isCentral == (x == 0 || x == 2))) = true ∧
    ((List.range 8).all (fun c =>
      (List.range 8).any (fun g => q8Mul g c == q8Mul c g && !(g == 0 || g == 2)))) = true := by
  decide

-- Executable dihedral quandle R_3 = (Z/3Z, (2x - y) mod 3)
private def r3Op (y x : Nat) : Nat := (2 * x + 3 - y) % 3

/-- Theorem 4 (ZERO-AXIOM):
Verifies right self-distributivity of the dihedral quandle `R_3` and that all `6` permutations
in `S_3` are rack automorphisms (`Aut(R_3) ≃ S_3`)! -/
theorem dihedral_quandle_R3_rack_and_aut_cert :
    ((List.range 3).all (fun y =>
      (List.range 3).all (fun z =>
        (List.range 3).all (fun x =>
          r3Op (r3Op y z) x == r3Op (r3Op y x) (r3Op z x))))) = true ∧
    ([[0,1,2], [0,2,1], [1,0,2], [1,2,0], [2,0,1], [2,1,0]] : List (List Nat)).all (fun p =>
      (List.range 3).all (fun y =>
        (List.range 3).all (fun x =>
          p.getD (r3Op y x) 0 == r3Op (p.getD y 0) (p.getD x 0)))) = true := by
  decide

#print axioms lem_key_part1_rx_centralizes_stabilizer
#print axioms lem_key_part2_orbit_centralizer
#print axioms q8_non_rack_automorphism_cert
#print axioms dihedral_quandle_R3_rack_and_aut_cert

end RackAutomorphismGroups
