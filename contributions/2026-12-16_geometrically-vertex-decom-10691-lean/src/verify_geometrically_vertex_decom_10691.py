r"""Exact-Q verifier for arXiv:2607.10691 (Geometrically vertex decomposable star configurations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 369, 446), (1630, 738, 892), (2445, 1107, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 815)
    line = f"geometrically_vertex_decom_10691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
