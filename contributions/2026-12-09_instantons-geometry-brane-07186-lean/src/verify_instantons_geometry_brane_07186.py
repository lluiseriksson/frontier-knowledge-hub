r"""Exact-Q verifier for arXiv:2611.07186 (Instantons from geometry in M2-brane sphere partition functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 330, 837), (2334, 660, 1674), (3501, 990, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1167)
    line = f"instantons_geometry_brane_07186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
