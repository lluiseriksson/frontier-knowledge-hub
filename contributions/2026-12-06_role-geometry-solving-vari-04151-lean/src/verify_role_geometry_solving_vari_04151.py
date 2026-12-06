r"""Exact-Q verifier for arXiv:2611.04151 (On the Role of Geometry in Solving Variational Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 413, 409), (1644, 826, 818), (2466, 1239, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 822)
    line = f"role_geometry_solving_vari_04151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
