# The lower envelope of the graph Grothendieck constant (arXiv:2612.07715)

- **Authors:** Jinsong Wu, Fulin Yang (`math.CO`, `math.FA`, `math.GR`)
- **Pure-stdlib zero-float verifier:** [verify_wu_yang_graph_grothendieck_envelope.py](verify_wu_yang_graph_grothendieck_envelope.py) — `18/18` exact-Q checks pass (`CERT_SHA256=f4473ece83fd2f838534d14996cbea63e3d4d87ae72c6428c82097ba7b971ac2`).
  - Verifies $K_{2,2}$ Hadamard cut vs SDP separation ($\kappa(K_{2,2}) \ge \sqrt{2}$), `prop:min-degree-transfer` average-degree convergence bounds, Lovász sandwich bounds (`th:main`), and explicit rational positive-vs-signed marginal probability table constructions (`lem:two`, `lem:analytic`).
- **Lean 4.36.0 kernel:** [WuYangGraphGrothendieckEnvelope.lean](lean/WuYangGraphGrothendieckEnvelope.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
