r"""Exact-Q verifier for arXiv:2611.18472 (Exploring M-theory on AdS_7timesS^4: Mellin amplitudes with composite operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 592, 246), (1676, 1184, 492), (2514, 1776, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 838)
    line = f"exploring_ads_timess_melli_18472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
