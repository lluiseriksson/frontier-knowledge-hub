# Cycle #1375 — NP-Hardness of the $L(2, 1)$-Labeling Problem on Unit Disk Graphs

- **Source:** [arXiv:2612.07528](https://arxiv.org/abs/2612.07528) (`cs.DS` / `cs.CG` / `cs.DM`)
- **Author:** Hirotaka Ono
- **Scope:** Exhaustive finite-domain verification of $4$-$L(2,1)$-labelings across Lemma `lem:P4` (Table `tab:P4`), Boolean equality wires (`lem:equality-wire`), exact $1$-in-$3$ SAT extension iff $|\{i : \varphi(\ell_i) \neq \varphi(c)\}| = 1$ on the $10$-vertex clause core (`lem:clause-core`), and exact integer unit-disk $K_{1,3}$ realization forcing $\{0, 4\}$ (vs. $K_{1,4}$ impossibility), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_l21_unit_disk_np_hardness.py`](verify_l21_unit_disk_np_hardness.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`L21UnitDiskNpHardness.lean`](lean/L21UnitDiskNpHardness.lean)
