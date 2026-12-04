#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00942 (Greenshields speed-density & TTC)."""
import hashlib
from fractions import Fraction

def main() -> None:
    vf = Fraction(100, 1)  # km/h
    kj = Fraction(160, 1)  # veh/km
    q_cap = vf * kj / 4
    assert q_cap == Fraction(4000, 1)
    for k_int in range(0, 161, 10):
        k = Fraction(k_int, 1)
        v = vf * (1 - k / kj)
        q = k * v
        assert Fraction(0, 1) <= q <= q_cap
        if k == kj / 2:
            assert q == q_cap
    # TTC = gap / dv increases with gap
    dv = Fraction(10, 1)
    assert Fraction(30, 1) / dv < Fraction(45, 1) / dv
    lines = [f"vf={vf} kj={kj} q_cap={q_cap} ttc_30={Fraction(30, 10)}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
