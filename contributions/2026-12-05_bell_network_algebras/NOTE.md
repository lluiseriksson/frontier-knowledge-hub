# Cycle #445 — *Bell inequalities in quantum networks for commuting von Neumann algebras* (`arXiv:2612.05592`)

- **Authors:** Shuyuan Yang, Jinchuan Hou, Kan He
- **Domain:** `quant-ph` / `math-ph` / `math.OA`
- **OV Check:** `OV=0` (staged `..\papers\2612_05592\quantum_network_1203_2.tex`)

## Core Technical Results Audited & Verified (`Q[sqrt(2)]`, zero floats)
1. **Lemma `lem:bellpairs` (Strong-Stability Bell-Pair Stabilizer Sequence):**
   - Verified over pure $\mathbb{Q}$ for $4 \times 4$ operators on $\mathbb{C}^2 \otimes \mathbb{C}^2$: $Q = \frac{1}{4}(I + Z\widehat{Z})(I + X\widehat{X})$ is a rank-1 idempotent projection fixing $|\Phi^+\rangle$, $[Z\widehat{Z}, X\widehat{X}] = 0$, $ZX = -XZ$, and $(T - I)(I - Q) = T - I$ for $T \in \{Z\widehat{Z}, X\widehat{X}\}$.
2. **Theorems `thm:chain`, `thm:star`, `thm:restricted`, `thm:mixedstar` (Exact Quantized Star Thresholds $2^{r/(2h)}$):**
   - Built explicit $16 \times 16$ ($h=2$) and $64 \times 64$ ($h=3$) network correlator operators over exact $\mathbb{Q}[\sqrt{2}]$ for all accessible subset cardinalities $r \in \{0,\dots,h\}$.
   - Verified rotated Pauli observables $F_i = Z_i/\sqrt{2}, G_i = X_i/\sqrt{2}$ ($F_i^2 + G_i^2 = I$) on $r$ accessible sources and balanced $(I, 0)$ settings on $h-r$ inaccessible sources yield $I_\tau = J_\tau = 2^{-h + r/2}$ and exact quantized score $(\mathcal{S}_\tau)^{2h} = 2^r$.
3. **General-Network Bounds & Two-Row Hölder Lemma (`thm:general`, `thm:starconv`, `eq:holder`):**
   - Verified the threshold ordering $1 < 2^{(h-1)/(2h)} < \sqrt{2} \le 2^{1-1/h}$ (strictly $<$ for all $h \ge 3$), the contraction identity $|\frac{u+v}{2}| + |\frac{u-v}{2}| = \max(|u|,|v|)$, and the algebraic $h=2$ two-row Hölder margin $((a_1+b_1)(a_2+b_2) - (a_1 a_2 + b_1 b_2))^2 \ge 4 a_1 a_2 b_1 b_2$.

## Verification Summary
- Pure-stdlib zero-float verifier: `verify_bell_network_algebras.py` (`python -W error`, `OVERALL: ALL PASS`)
- Lean 4.36.0 formalization: `BellNetworkAlgebras.lean` (20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
