#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02360 (VMFSTREAM two-timescale decay invariant)."""
import hashlib
from fractions import Fraction

def main() -> None:
    lam = Fraction(9, 10)  # a=9, d=10
    m = Fraction(1, 1)
    cap = m / (1 - lam)
    assert cap == Fraction(10, 1)
    s = Fraction(0, 1)
    inputs = [Fraction(1, 1), Fraction(4, 5), Fraction(1, 1), Fraction(3, 5), Fraction(9, 10)] * 6
    for x in inputs:
        s = lam * s + x
        assert s <= cap
    # Fixed point check
    assert lam * cap + m == cap
    lines = [f"lam={lam} cap={cap} s_final={s}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
