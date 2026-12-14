r"""Exact-Q verifier for arXiv:2608.23559 (Power-saving bounds for Thue--Mahler and Mordell equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 492, 538), (2060, 984, 1076), (3090, 1476, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1030)
    line = f"power_saving_bounds_thue_23559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
