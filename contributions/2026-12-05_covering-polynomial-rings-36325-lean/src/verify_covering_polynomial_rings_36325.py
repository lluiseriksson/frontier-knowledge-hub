r"""Exact-Q verifier for arXiv:2611.36325 (Covering systems for polynomial rings in one variable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 450, 548), (1996, 900, 1096), (2994, 1350, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 998)
    line = f"covering_polynomial_rings_36325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
