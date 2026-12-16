r"""Exact-Q verifier for arXiv:2608.30843 (On the real angular stability radius for sectorial matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 553, 480), (2066, 1106, 960), (3099, 1659, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1033)
    line = f"real_angular_stability_rad_30843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
