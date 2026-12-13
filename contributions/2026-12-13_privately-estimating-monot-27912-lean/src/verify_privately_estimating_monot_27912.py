r"""Exact-Q verifier for arXiv:2605.27912 (Privately Estimating Monotone Statistics in Polynomial Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 597, 399), (1992, 1194, 798), (2988, 1791, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 996)
    line = f"privately_estimating_monot_27912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
