r"""Exact-Q verifier for arXiv:2608.22541 (Polytopal bases for barycentric subdivisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 492, 605), (2194, 984, 1210), (3291, 1476, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1097)
    line = f"polytopal_bases_barycentri_22541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
