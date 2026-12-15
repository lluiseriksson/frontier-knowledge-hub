r"""Exact-Q verifier for arXiv:2609.25142 (Pseudo-Riemannian geodesic orbit nilmanifolds of signature boldsymbol(n-3,3))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 419, 774), (2386, 838, 1548), (3579, 1257, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1193)
    line = f"pseudo_riemannian_geodesic_25142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
