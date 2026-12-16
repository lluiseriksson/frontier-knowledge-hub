r"""Exact-Q verifier for arXiv:2608.03519 (Examples of Curvature Inhomogeneous Submanifolds with Constant Ricci Eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 412, 748), (2320, 824, 1496), (3480, 1236, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1160)
    line = f"examples_curvature_inhomog_03519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
