# Cycle #1353 — Backbite Reconfiguration of Hamiltonian Paths under Ore's Condition

- **Source:** [arXiv:2612.06842](https://arxiv.org/abs/2612.06842) (`math.CO`)
- **Author:** Albi Kazazi
- **Scope:** Exhaustive Hamiltonian-path backbite reconfiguration graph construction $R(G)$ on Ore graphs ($C_4, C_5+e, K_{3,3}, K_{2,2,2}$, asymmetric $6$- and $7$-vertex Ore graphs), verifying full connectivity & diameter bounds (`thm:main`), `lem:closing` on all non-adjacent endpoint paths, `lem:rotate` ($\mathrm{dist}(AB, BA) \le 2$), plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_ore_hamiltonian_backbite_reconfig.py`](verify_ore_hamiltonian_backbite_reconfig.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`OreHamiltonianBackbiteReconfig.lean`](lean/OreHamiltonianBackbiteReconfig.lean)
