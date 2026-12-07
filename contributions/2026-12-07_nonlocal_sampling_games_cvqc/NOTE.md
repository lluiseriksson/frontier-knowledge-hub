# arXiv:2612.07873 (`quant-ph`, `cs.CC`, `cs.CR`) — Nonlocal Sampling Games and Classical Verification of Quantum Sampling

- **Title:** Nonlocal Sampling Games and Classical Verification of Quantum Sampling
- **Authors:** Alexander Kulpe (Ruhr-Universität Bochum / LMU München), Giulio Malavolta (Bocconi University), Simon Schmidt (Ruhr-Universität Bochum), Michael Walter (LMU München)
- **arXiv ID:** `2612.07873`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Sampling Self-Testing Framework (`sampling-game.tex`):** Formalizes nonlocal sampling games where classical non-communicating provers are tested via scoring rules, certifying that conditioned on sampling question pairs, the extracted transcript output distribution is $\varepsilon$-close in total variation distance to a target quantum distribution.
2. **Hamiltonian Sampling Game Universal Theorem (`GH.tex`, `hamiltonian-sampling-game.tex`):** Reducing any $\mathsf{SampBQP}$ circuit to the Feynman–Kitaev $k$-local $XZ$-Hamiltonian and combining Pauli twirl, anticommutation, commutation, and Pauli extraction subtests yields a universal sampling self-test with classical verifier ($2$-prover unconditionally; $1$-prover under OSP/TCF assumptions).
3. **Effective Gowers–Hatami Isometry Rounding (`intro.tex`):** For any $\varepsilon$-approximate representation $f(g)$ of a finite group $G$, constructing an explicit efficient isometry $V$ with $f(g) \approx V^\dagger R(g) V$ rounds near-optimal quantum strategies into exact representations whenever uniform group superpositions and controlled evaluations are efficient.

## Verification Artifacts
- Exact Python verifier: `verify_nonlocal_sampling_games_cvqc.py` (pure stdlib `Fraction` & $\mathbb{Q}(i)$ exact verifier checking total variation distance $\mathrm{TV}(p,q) = \frac{1}{2}\sum |p_x - q_x| \in [0, 1]$ and triangle inequality, exact Pauli $XZ + ZX = 0$ anticommutation & twirl stabilizer averages, and exact finite group $\mathbb{Z}_3$ / $S_2$ Gowers–Hatami orthogonalization $V^\dagger R(g) V$ rounding check).
- Formal Lean 4.36.0 module: `lean/NonlocalSamplingGamesCVQC.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
