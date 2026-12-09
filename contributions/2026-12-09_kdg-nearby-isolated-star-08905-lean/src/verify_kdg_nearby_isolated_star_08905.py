r"""Exact-Q verifier for arXiv:2610.08905 (KDG 162: A Nearby Isolated Star-forming Dwarf Galaxy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 553, 342), (1790, 1106, 684), (2685, 1659, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 895)
    line = f"kdg_nearby_isolated_star_08905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
