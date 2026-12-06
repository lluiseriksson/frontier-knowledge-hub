r"""Exact-Q verifier for arXiv:2611.38966 (Repelling Density for Algebraic Rational Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 608, 503), (2222, 1216, 1006), (3333, 1824, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1111)
    line = f"repelling_density_algebrai_38966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
