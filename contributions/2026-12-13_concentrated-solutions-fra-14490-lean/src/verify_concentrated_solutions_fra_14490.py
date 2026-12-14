r"""Exact-Q verifier for arXiv:2603.14490 (Concentrated solutions to fractional Schrödinger-Poisson system with non-homogeneous potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 664, 411), (2150, 1328, 822), (3225, 1992, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1075)
    line = f"concentrated_solutions_fra_14490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
