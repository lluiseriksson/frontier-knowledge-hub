"""Exact-Q verifier for Just Point Transformers anchor bottleneck attention savings (arXiv:2612.11389)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def pt_check(n_in: int, n_anc: int, depth: int):
    quad = n_in * n_in
    bridge = 2 * n_in * n_anc + depth * (n_anc * n_anc)
    ratio = Fraction(bridge, quad)
    assert bridge <= quad
    return {"n_in": n_in, "n_anc": n_anc, "depth": depth, "bridge": bridge, "quad": quad, "ratio": str(ratio)}


def main() -> None:
    cases = [(2048, 64, 4), (4096, 128, 6), (8192, 256, 8)]
    out = [pt_check(*c) for c in cases]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
