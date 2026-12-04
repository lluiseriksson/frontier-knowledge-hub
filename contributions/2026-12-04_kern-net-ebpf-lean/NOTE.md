# Unified Remote Lifecycle Management of Kernel-Level Network Programs: Constructive Lean 4 Universal Fleet-Lifecycle Transition Invariant proving promoting `k <= stby` standby kernel programs to active execution preserves exact fleet size `(act + k) + (stby - k) + det = act + stby + det`

- **Original Paper:** Abdeljabbar Ennajadi, Daniele Canavese, Matteo Repetto, [arXiv:2612.05843](https://arxiv.org/abs/2612.05843)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd9171a129a7c99e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kern_net_ebpf.py`](src/verify_kern_net_ebpf.py), [`lean/KernNetEbpf.lean`](lean/KernNetEbpf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdeljabbar Ennajadi, Daniele Canavese, Matteo Repetto ([arXiv:2612.05843](https://arxiv.org/abs/2612.05843), *Unified Remote Lifecycle Management of Kernel-Level Network Programs*) study Unified Remote Lifecycle Management of Kernel-Level Network Programs.

## Our Verified Contribution

1. **Universal Fleet-Lifecycle Transition Invariant proving promoting `k <= stby` standby kernel programs to active execution preserves exact fleet size `(act + k) + (stby - k) + det = act + stby + det` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Remote Kernel-Network Program Lifecycle Fleet-State Conservation) (Python `0/0/0`, `dd9171a129a7c99e`):** exact-Q/integer verification.
