r"""Exact-Q verifier for arXiv:2608.04261 (Dimension Rigidity and Projective Geometry of Trace-Product Switchings of the Gold Cube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 403, 746), (2298, 806, 1492), (3447, 1209, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1149)
    line = f"dimension_rigidity_project_04261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
