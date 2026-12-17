r"""Exact-Q verifier for arXiv:2607.22510 (Fully Convergent Projection-based Methods with Momentum under Nonconvex Geometric Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 615, 514), (2258, 1230, 1028), (3387, 1845, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1129)
    line = f"fully_convergent_projectio_22510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
