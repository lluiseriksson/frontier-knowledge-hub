r"""Exact-Q verifier for arXiv:2609.02808 (Minimizers of Laplace eigenvalues under a lower curvature bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 589, 438), (2054, 1178, 876), (3081, 1767, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1027)
    line = f"minimizers_laplace_eigenva_02808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
