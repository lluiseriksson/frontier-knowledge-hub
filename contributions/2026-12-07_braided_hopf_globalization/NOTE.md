# Cycle 1409 — Globalization of Partial Hopf Actions in Braided Monoidal Categories

- **arXiv ID**: `2612.06807` (`math.QA`, `math.CT`, `math.RA`)
- **Authors**: Fabio Calderón, Héctor Pinedo
- **Title**: *Globalization of partial Hopf actions in braided monoidal categories*

## Key Mathematical Structure
1. **Partial Module Algebra Axioms (`def:partial_act`, `(PA1)-(PA3)`)**: In a braided monoidal category `\mathcal{C}`, a partial left `H`-module algebra `(A, \gamma)` satisfies unitality `\gamma \circ (u_H \otimes \mathrm{id}_A) = \mathrm{id}_A` (`PA1`), braided twisted product compatibility (`PA2`), and left partial associativity (`PA3`), weakening unit `H`-linearity.
2. **Braided Globalization Construction (`lem:B_module_alg`, `thm:globalization`)**: In an abelian left-closed braided category `\mathcal{C}` with Hopf algebra `H`, transposing `\gamma` to `\theta: A \to [H, A]` and acting via `\delta := \triangleright \circ (\mathrm{id}_H \otimes \theta)` produces `B = \mathrm{Im}(\delta)`, a non-unital global `H`-module algebra containing `A` via split monomorphism `\theta_0: A \to B` (`\pi \circ \theta_0 = \mathrm{id}_A`, `\pi \circ e^\delta = \gamma`).
3. **Unital Right Ideal & Universality (`lem:ideal1`, `thm:uniqueness`, `thm:universal`)**: Setting `\rho := m_A \circ (\mathrm{id}_A \otimes \pi): A \otimes B \to A` turns `(A, \theta_0, \rho)` into a unital right ideal of `B` (`\rho \circ (\rho \otimes \mathrm{id}_B) = \rho \circ (\mathrm{id}_A \otimes m_B)`), realizing `(B, \triangleright_B, \theta_0)` as an enveloping action with canonical minimal quotient uniqueness.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, zero float): [verify_braided_hopf_globalization.py](verify_braided_hopf_globalization.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [BraidedHopfGlobalization.lean](lean/BraidedHopfGlobalization.lean)
