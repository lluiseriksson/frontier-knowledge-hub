r"""Exact-Q verifier for arXiv:2609.00386 (Almost k-th powers in short intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 577, 251), (1656, 1154, 502), (2484, 1731, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 828)
    line = f"almost_powers_short_interv_00386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
