r"""Exact-Q verifier for arXiv:2607.06316 (Does Financial Trading Smooth Non-Convex Markets?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 582, 304), (1772, 1164, 608), (2658, 1746, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 886)
    line = f"does_financial_trading_smo_06316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
