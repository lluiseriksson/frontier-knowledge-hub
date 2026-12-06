# Intrinsic Tensor Products and a Ganea-Type Extension of the Five-Term Exact Sequence (Deval–Hartl–Van der Linden, `arXiv:2512.03951`)

- **Cycle:** `972`
- **Date:** `2026-12-06`
- **Paper:** *Intrinsic tensor products and a Ganea-type extension of the five-term exact sequence* (`tensor.tex`)
- **Authors:** Bo Shan Deval, Manfred Hartl, Tim Van der Linden
- **ArXiv:** `2512.03951` (`math.CT`, `math.AT`, `math.GR`)
- **Primary Lemma:** `deval_hartl_vanderlinden_intrinsic_tensor_ganea`
- **Verification:** `OVH Python (verify_deval_hartl_vanderlinden_intrinsic_tensor_ganea.py, -W error) + Lean 4.36.0 (DevalHartlVanDerLindenIntrinsicTensorGanea.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Intrinsic Bilinear Cosmash Product & Cross-Effect Right-Exactness:**
   Defines a canonical symmetric bi-right-exact (bi-cocontinuous in varieties) bilinear product $A \ast B$ on objects of a semi-abelian category as the cosmash product $A \diamond B$ in the $2$-nilpotent reflection $\mathrm{Nil}_2(\mathcal{C})$, proved right-exact via cross-effects of bifunctors.
2. **Operadic Recognition & Associativity Criterion:**
   Every symmetric bi-cocontinuous bifunctor on an abelian variety of algebras arises as the intrinsic bilinear product for algebras over a $2$-nilpotent symmetric operad in $\mathsf{Ab}$; over a commutative ring $R$, associativity holds whenever the unary operations are scalar multiplications.
3. **Brown–Loday Comparison & Categorical Six-Term Ganea Sequence:**
   Compares $A \ast B$ with the Brown–Loday non-abelian tensor product, characterizes abelian extensions via internal action cores (generalizing tensor products of group/Lie-algebra representations to Beck modules), and establishes the categorical Ganea six-term exact homology sequence extending the Stallings–Stammbach five-term sequence.
