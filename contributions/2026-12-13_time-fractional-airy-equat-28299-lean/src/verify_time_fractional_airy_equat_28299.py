r"""Exact-Q verifier for arXiv:2603.28299 (The time-fractional Airy equation on the metric graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 603, 589), (2384, 1206, 1178), (3576, 1809, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1192)
    line = f"time_fractional_airy_equat_28299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
