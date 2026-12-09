# QueueRecall: Host-Side Issuance Frontiers for RoCE-Class GPU Fabrics (`arXiv:2612.10348`)

- **Cycle:** `#2608` | **Contrib:** `#21498` | **Sweep:** `#23729`
- **Opportunity ID:** `OPP-2026-12-09-23634`
- **Domain:** `Networking and Internet Architecture, RoCE GPU Fabrics (cs.NI)`
- **Python Verifier (`-W error`):** [`verify_queue_recall_gpu_exposure.py`](./verify_queue_recall_gpu_exposure.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=598153d98d9836b490705412a6a5ea85c9ed1c3b31734b0b32f3bf81f36ad0bf`
- **Lean 4.36.0 Module:** [`lean/QueueRecallGpuExposure.lean`](./lean/QueueRecallGpuExposure.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exposure recurrence x_q[e+1] = max(0, x_q[e]+p_q[e]-s_q[e]), protected-window drain certificates x_q[e_f]<=kappa_q, and host-stage conservation.

- Verified 3 exact-integer protected drain [5,3,0,0]->0, host-stage issuance conservation, and epoch dispatch budget checks
- Formalized 20 Init-only Lean 4.36.0 theorems including certificate_drain_sufficiency, host_stage_conservation_step, and exposure_drains_when_service_ge (ALL_ZERO_BAD)
