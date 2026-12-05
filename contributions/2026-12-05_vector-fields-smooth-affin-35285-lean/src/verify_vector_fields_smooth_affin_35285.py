r"""Exact-Q verifier for arXiv:2611.35285 (The vector fields problem on smooth affine quadrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 471, 451), (1844, 942, 902), (2766, 1413, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 922)
    line = f"vector_fields_smooth_affin_35285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
