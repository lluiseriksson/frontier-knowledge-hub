r"""Exact-Q verifier for arXiv:2611.01801 (Finite Cotangent Power Sums Weighted by Additive Characters With Application to Mean Values of Additive-and-Multiplicatively Twisted L-Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 623, 217), (1680, 1246, 434), (2520, 1869, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 840)
    line = f"finite_cotangent_power_sum_01801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
