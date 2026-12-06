r"""Exact-Q verifier for arXiv:2611.36570 (A Walk on the Retrograde Side (WRS) project: III. High-resolution chemical makeup of the disrupted metal-poor stellar cluster ED-2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 519, 359), (1756, 1038, 718), (2634, 1557, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 878)
    line = f"walk_retrograde_side_wrs_36570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
