# Many-server queues with heavy-tailed batch arrivals and reneging: Constructive Lean 4 Universal Arrival-Service-Reneging Conservation proving positive customer reneging `1 <= nRen` strictly bounds served throughput below total batch arrivals `nServ < nServ + nRen` with exact abandonment count `nRen`

- **Original Paper:** Xinghu Jin, Guodong Pang, Qiyang Pei, Lihu Xu, [arXiv:2612.05182](https://arxiv.org/abs/2612.05182)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`28e308b63cfd44de`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_many_srv_reneg_q.py`](src/verify_many_srv_reneg_q.py), [`lean/ManySrvRenegQ.lean`](lean/ManySrvRenegQ.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinghu Jin, Guodong Pang, Qiyang Pei, Lihu Xu ([arXiv:2612.05182](https://arxiv.org/abs/2612.05182), *Many-server queues with heavy-tailed batch arrivals and reneging*) study Many-server queues with heavy-tailed batch arrivals and reneging.

## Our Verified Contribution

1. **Universal Arrival-Service-Reneging Conservation proving positive customer reneging `1 <= nRen` strictly bounds served throughput below total batch arrivals `nServ < nServ + nRen` with exact abandonment count `nRen` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Heavy-Tailed Many-Server Queue Reneging Conservation Law) (Python `0/0/0`, `28e308b63cfd44de`):** exact-Q/integer verification.
