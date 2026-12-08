# Topological Entanglement Entropy via Irreducible Correlations (`arXiv:2612.10265`)

**Paper:** *Unraveling the structure of topological entanglement entropy through irreducible correlations* (arXiv:2612.10265).

## Verified Mathematical Content
- Exact $\mathbb{F}_2$ symplectic Pauli tableau construction of the $6\times 6$ Kitaev Toric Code (72 qubits), Levin-Wen annulus conditional mutual information identity ($S_{LW} = 1$ bit), and quotient rank $\dim S_{ABC} - \dim(S_{AB}+S_{BC}) = 2$ (`theorem1`).
- Multi-scale irreducible correlation filtration across the $3\times 5$ Toric Code (`theorem2`, $C^{(3)}+C^{(4)}+C^{(5)} = 30$) and spurious TEE detection on a 6-qubit periodic cluster state (`theorem3`, `corollary1`, $\dim S_{ABC} - \dim(S_{AB}+S_{BC}) = 2$).
- `verify_topological_entanglement_ic.py` (`CHECKS=2712/2712`), `lean/TopologicalEntanglementIc.lean` (20 `Init`-only theorems, `ALL_ZERO_BAD`).
