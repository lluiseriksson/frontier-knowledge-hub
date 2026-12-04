# From Process Logs to Overload Decisions: Modeling and Controlled Stress Probing: Constructive Lean 4 Universal overload-trigger bound proving injecting stress probe `p` exceeding residual service headroom (`cap < base + p`) guarantees strictly positive overload excess `1 <= (base + p) - cap`

- **Original Paper:** Ilia Karpov, Artem Voytetskiy, Vadim Ayuyev, [arXiv:2612.01631](https://arxiv.org/abs/2612.01631)
- **Date (UTC):** 2026-12-04T09:45:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`775422054b6c9501`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_proc_overload_probe.py`](src/verify_proc_overload_probe.py), [`lean/ProcOverloadProbe.lean`](lean/ProcOverloadProbe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ilia Karpov, Artem Voytetskiy, Vadim Ayuyev ([arXiv:2612.01631](https://arxiv.org/abs/2612.01631), *From Process Logs to Overload Decisions: Modeling and Controlled Stress Probing*) study From Process Logs to Overload Decisions: Modeling and Controlled Stress Probing.

## Our Verified Contribution

1. **Universal overload-trigger bound proving injecting stress probe `p` exceeding residual service headroom (`cap < base + p`) guarantees strictly positive overload excess `1 <= (base + p) - cap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Process-Log Controlled Overload-Probing Exceedance Law) (Python `0/0/0`, `775422054b6c9501`):** exact-Q/integer verification.
