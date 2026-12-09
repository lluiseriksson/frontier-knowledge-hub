"""Exact-Q verifier for arXiv:2612.11081 (SHARD head-aware slicing & KD convex loss)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_shard_slice(heads: int, d_sub: int, m_sub: int, d_max: int, m_max: int, alpha: Fraction, l_ce: Fraction, l_kd: Fraction) -> dict[str, str]:
    assert 1 <= d_sub <= d_max and 1 <= m_sub <= m_max and heads >= 1
    assert Fraction(0, 1) <= alpha <= Fraction(1, 1)
    qkv_sub = 3 * heads * d_sub
    qkv_max = 3 * heads * d_max
    mlp_sub = 2 * d_sub * m_sub
    mlp_max = 2 * d_max * m_max
    assert qkv_sub <= qkv_max and mlp_sub <= mlp_max
    loss = (1 - alpha) * l_ce + alpha * l_kd
    assert min(l_ce, l_kd) <= loss <= max(l_ce, l_kd)
    return {
        "qkv_ratio": str(Fraction(qkv_sub, qkv_max)),
        "mlp_ratio": str(Fraction(mlp_sub, mlp_max)),
        "loss": str(loss),
    }


def main() -> None:
    cases = [
        (8, 32, 128, 64, 256, Fraction(1, 2), Fraction(4, 5), Fraction(2, 5)),
        (12, 48, 192, 64, 256, Fraction(1, 4), Fraction(3, 4), Fraction(1, 1)),
        (4, 64, 256, 64, 256, Fraction(1, 1), Fraction(1, 2), Fraction(1, 3)),
    ]
    out = [check_shard_slice(*c) for c in cases]
    assert out[0]["qkv_ratio"] == "1/2" and out[0]["mlp_ratio"] == "1/4" and out[0]["loss"] == "3/5"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
