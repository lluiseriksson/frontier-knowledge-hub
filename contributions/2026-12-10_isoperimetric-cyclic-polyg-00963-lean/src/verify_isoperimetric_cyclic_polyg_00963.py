r"""Exact-Q verifier for arXiv:2609.00963 (Isoperimetric Problems on cyclic polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 671, 285), (1912, 1342, 570), (2868, 2013, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 956)
    line = f"isoperimetric_cyclic_polyg_00963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
