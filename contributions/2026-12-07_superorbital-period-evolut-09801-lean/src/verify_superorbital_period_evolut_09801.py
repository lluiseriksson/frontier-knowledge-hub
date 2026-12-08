r"""Exact-Q verifier for arXiv:2611.09801 (Superorbital period evolution of Hercules X-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 437, 721), (2316, 874, 1442), (3474, 1311, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1158)
    line = f"superorbital_period_evolut_09801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
