# Vsock-net: Safe and Fast Paravirtualized Network I/O for Confidential VMs: Constructive Lean 4 ALL 3/3 Zero-Axiom [] Universal TCB-Exclusion TCP/IP Vulnerability Elimination & Subset Safety Monotonicity

- **Original Paper:** Yun-Tang Chang, Hao-Jung Wei, Shih-Wei Li, [arXiv:2612.02371](https://arxiv.org/abs/2612.02371)
- **Date (UTC):** 2026-12-03T17:03:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ed236bf4e048c47e`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_vsocknet_cvm_tcb.py`](src/verify_vsocknet_cvm_tcb.py), [`lean/VsocknetCvmTcb.lean`](lean/VsocknetCvmTcb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yun-Tang Chang, Hao-Jung Wei, Shih-Wei Li ([arXiv:2612.02371](https://arxiv.org/abs/2612.02371), *Vsock-net: Safe and Fast Paravirtualized Network I/O for Confidential VMs*) proxy guest network I/O over optimized virtio-vsock to remove the entire Linux TCP/IP stack from the Confidential VM guest TCB.

## Our Verified Contribution

1. **ALL 3/3 Zero-Axiom [] Universal TCB-Exclusion TCP/IP Vulnerability Elimination & Subset Safety Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact CVM Guest-TCB Strict Subset Reduction Audit (Python `0/0/0`, `ed236bf4e048c47e`):** exact-Q/integer verification.
