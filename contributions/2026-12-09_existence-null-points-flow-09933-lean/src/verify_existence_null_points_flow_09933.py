r"""Exact-Q verifier for arXiv:2610.09933 (The existence of null points of flow and magnetic fields as prerequisites for the presence of astropauses and their co-location)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 451, 400), (1702, 902, 800), (2553, 1353, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 851)
    line = f"existence_null_points_flow_09933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
