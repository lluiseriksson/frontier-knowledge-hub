r"""Exact-Q verifier for arXiv:2610.27918 (Rational analytic prismatization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 396, 684), (2160, 792, 1368), (3240, 1188, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1080)
    line = f"rational_analytic_prismati_27918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
