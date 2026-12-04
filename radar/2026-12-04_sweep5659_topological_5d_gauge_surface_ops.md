# Sweep #5659 — 5d Haydys-Witten Surface Ops & SU(2) Holonomy Audit (`arXiv:2612.04754`, Cycle #405)

- **Date:** 2026-12-04
- **Paper:** *Topological 5d N=2 Gauge Theory with Surface Operators: From a Surface Unknot Detector, to ECH = HM = HF, and A_inf-n-categories*, `arXiv:2612.04754` (`math.AG`)
- **Contribution:** [#5495 — `contributions/2026-12-04_topological_5d_gauge_surface_ops/NOTE.md`](../contributions/2026-12-04_topological_5d_gauge_surface_ops/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5684` | **Lemma ID:** `LEM-2026-12-04-333315765`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `670114673e444647f6d24575b663ae59230db36eb836bf8228637ee09deca4e7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Audited lines 1236-1240 & 1312-1316: identified omitted imaginary unit i in diag(e^{2*pi*alpha}, e^{-2*pi*alpha}) where Tr > 299/64 contradicts SU(2)_traceless = diag(i,-i) at alpha = 1/4.
Verified exact moduli dimension 8k'-3 === 5 (mod 8) != 0 on (S^4, S^2), large-gauge quantization alpha in {1/4,1/2,3/4}, CZ iterate parity mod 2, and ECH cylinder gluing additivity.
Verified R_zeta^2 = I across rational Pythagorean triples for zeta-deformed 3d Hitchin equations and formalized 20 constructive Lean 4.36.0 theorems (0 Classical.choice).
