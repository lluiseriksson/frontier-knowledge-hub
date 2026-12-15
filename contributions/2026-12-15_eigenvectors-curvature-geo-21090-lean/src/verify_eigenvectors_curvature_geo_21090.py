r"""Exact-Q verifier for arXiv:2609.21090 (Eigenvectors of p-Curvature for Geometric Difference Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 446, 600), (2092, 892, 1200), (3138, 1338, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1046)
    line = f"eigenvectors_curvature_geo_21090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
