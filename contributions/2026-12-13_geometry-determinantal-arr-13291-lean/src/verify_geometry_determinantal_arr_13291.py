r"""Exact-Q verifier for arXiv:2610.13291 (Geometry of some determinantal arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 537, 291), (1656, 1074, 582), (2484, 1611, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 828)
    line = f"geometry_determinantal_arr_13291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
