# Torsion Whitehead Group TK_1 of Graded and Valued Division Algebras (arXiv:2607.17231)

- **Authors:** Huynh Viet Khanh, Nguyen Duc Anh Khoa, Adrian R. Wadsworth, *The group $\mathrm{TK}_1$ of graded and valued division algebras*, arXiv:2607.17231 (`math.RA`, `math.GR`, `math.KT`).
- **Core Results:**
  1. **Exact Congruence Sequence & Residue Obstruction $\mathbf{H}$:** For a tame valued division algebra $D$ over a Henselian-valued center $K$, constructs the exact sequence
     $$1 \longrightarrow \mathbf{H} \longrightarrow \mathrm{TK}_1(D) \longrightarrow \mathrm{TK}_1(\mathrm{gr}(D)) \longrightarrow 1,$$
     where $\mathrm{TK}_1(D)$ is the torsion subgroup of $K_1(D) = D^*/[D^*,D^*]$, identifying $\mathbf{H} \cong \mu_K[p]$ (the $p$-primary roots of unity in $K$) when $\operatorname{char}(\overline{K}) = p > 0$, and $\mathbf{H} = 1$ (no congruence obstruction) when $\operatorname{char}(\overline{K}) = 0$.
  2. **Explicit Graded Descriptions & Stability:** Expresses $\mathrm{TK}_1(E)$ of finite-dimensional graded division algebras $E$ via the grade group $\Gamma_E$, degree-$0$ component $E_0$, and conjugation action $E^* \curvearrowright E_0$ across unramified, totally ramified, and semiramified cases, and proves stability $\mathrm{TK}_1(E) \cong \mathrm{TK}_1(q(E))$ together with a new proof of $\mathrm{SK}_1(E) \cong \mathrm{SK}_1(q(E))$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_tk1_graded_valued_division_alg.py`) testing reduced norm $\mathrm{Nrd}$, commutator quotient torsion $\mathrm{TK}_1$ and $\mathrm{SK}_1$ subgroups in finite/cyclotomic quaternion and symbol algebras, Henselian $1 + \mathfrak{m}_D$ $p$-torsion wild/tame obstruction $\mu_K[p]$, and graded stability invariants.
  - Axiom-free Lean 4.36.0 formalization (`Tk1GradedValuedDivisionAlg.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
