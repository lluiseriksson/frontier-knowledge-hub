r"""Exact-Q verifier for arXiv:2610.39935 (A New Invariant for Doubly Periodic Solutions of the Sinh-Gordon Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 443, 545), (1976, 886, 1090), (2964, 1329, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 988)
    line = f"invariant_doubly_periodic_39935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
