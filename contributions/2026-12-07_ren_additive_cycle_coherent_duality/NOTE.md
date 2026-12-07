# Additive cycle complex and coherent duality (arXiv:2406.01212)

- **Author:** Fei Ren (`math.AG`, `math.KT`)
- **Pure-stdlib zero-float verifier:** [verify_ren_additive_cycle_coherent_duality.py](verify_ren_additive_cycle_coherent_duality.py) — `240/240` exact-Q checks pass (`CERT_SHA256=55d8a9de16e3c0b6d80a5e90358c5bf61df2245570f0cdb8458292a1232cb181`).
  - Verifies Kato's mapping cone complex $K_{X,\log} := \mathrm{Cone}(K_X \xrightarrow{C-1} K_X)[-1] \to K_X$ (`(a,b) |-> a`), $D^2 = 0$, Cartier operator commutativity mod $p \in \{2,3,5,7\}$, exact equality $\ker(C) = \mathrm{im}(d)$ on $\mathbb{F}_p[t]\,dt$, and modulus $M \ge 2$ residue vanishing for $i_{1*}$ compatibility.
- **Lean 4.36.0 kernel:** [RenAdditiveCycleCoherentDuality.lean](lean/RenAdditiveCycleCoherentDuality.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
