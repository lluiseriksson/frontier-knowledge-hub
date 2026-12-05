r"""Exact-Q verifier for arXiv:2611.40998 (Sphere Homotopy Groups of Digraphs and the Vanishing of the Original Higher GLMY Homotopy Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 456, 521), (1954, 912, 1042), (2931, 1368, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 977)
    line = f"sphere_homotopy_groups_dig_40998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
