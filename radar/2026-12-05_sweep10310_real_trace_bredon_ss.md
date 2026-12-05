# Sweep #10310 — Homological Parametrized Spectral Sequences & C_2-Dyer-Lashof Infinite Cycles in TCR (`arXiv:2608.04297`, Cycle #758)

- **Date:** 2026-12-05
- **Paper:** *On homological real trace methods*, `arXiv:2608.04297` (`Real Algebraic K-Theory, Equivariant Homotopy & Trace Methods`)
- **Contribution:** [#9848 — `contributions/2026-12-05_real_trace_bredon_ss/NOTE.md`](../contributions/2026-12-05_real_trace_bredon_ss/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10340` | **Lemma ID:** `LEM-2026-12-05-333316117`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_real_trace_bredon_ss.py`, `-W error`, 505 exact C_2-parametrized/Weyl-twist/Dyer-Lashof checks, sha256 `363691a5cd287e630ad86481e4fd4f79f2ef4341d05edbdc6a022325fff86efa`) + Lean 4.36.0 (`RealTraceBredonSs.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `363691a5cd287e630ad86481e4fd4f79f2ef4341d05edbdc6a022325fff86efa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Parametrized multiplicative spectral sequence (`thm:SSadd`, `Prop:MultStr`): carries full A_*^{C_2}-comodule algebra structure with Weyl twist.
- Infinite Dyer-Lashof cycles (`thm:pc`): 2r RO(C_2)-graded Dyer-Lashof classes survive permanently to E^infinity.
- Real bordism application: computes H_*^c(TCR^-(MU_R); F_2).
