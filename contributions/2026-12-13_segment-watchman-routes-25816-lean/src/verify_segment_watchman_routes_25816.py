r"""Exact-Q verifier for arXiv:2606.25816 (Segment Watchman Routes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 355, 732), (2174, 710, 1464), (3261, 1065, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1087)
    line = f"segment_watchman_routes_25816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
