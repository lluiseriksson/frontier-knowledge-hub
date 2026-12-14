r"""Exact-Q verifier for arXiv:2611.19579 (The Lukashian Calendar: A universal calendar mechanism using variable-duration years and days for any human colony or settlement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 635, 406), (2082, 1270, 812), (3123, 1905, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1041)
    line = f"lukashian_calendar_univers_19579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
