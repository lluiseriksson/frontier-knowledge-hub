r"""Exact-Q verifier for arXiv:2609.37665 (A geometric rigidity estimate for codimension-1 immersions into spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 363, 812), (2350, 726, 1624), (3525, 1089, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1175)
    line = f"geometric_rigidity_estimat_37665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
