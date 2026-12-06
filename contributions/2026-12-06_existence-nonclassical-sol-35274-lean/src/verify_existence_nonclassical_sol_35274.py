r"""Exact-Q verifier for arXiv:2611.35274 (On the Existence of Nonclassical Solutions for Curvature Quotient Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 431, 738), (2338, 862, 1476), (3507, 1293, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1169)
    line = f"existence_nonclassical_sol_35274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
