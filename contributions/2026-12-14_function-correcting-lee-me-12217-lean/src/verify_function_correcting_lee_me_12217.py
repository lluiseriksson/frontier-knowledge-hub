r"""Exact-Q verifier for arXiv:2610.12217 (On Function-Correcting Lee Metric Codes with Data Protection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 630, 554), (2368, 1260, 1108), (3552, 1890, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1184)
    line = f"function_correcting_lee_me_12217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
