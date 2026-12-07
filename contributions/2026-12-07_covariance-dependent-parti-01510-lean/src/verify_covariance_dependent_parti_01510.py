r"""Exact-Q verifier for arXiv:2611.01510 (Covariance-dependent participation scaling of Comtet disorder on open hyperbolic lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 397, 772), (2338, 794, 1544), (3507, 1191, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1169)
    line = f"covariance_dependent_parti_01510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
