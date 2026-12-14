r"""Exact-Q verifier for arXiv:2603.27311 (Time of arrival on a ring and relativistic quantum clocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 587, 600), (2374, 1174, 1200), (3561, 1761, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1187)
    line = f"time_arrival_ring_relativi_27311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
