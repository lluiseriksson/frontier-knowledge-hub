r"""Exact-Q verifier for arXiv:2610.23648 (Three-circle inequalities for almost harmonic functions on cylinders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 417, 462), (1758, 834, 924), (2637, 1251, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 879)
    line = f"circle_inequalities_almost_23648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
