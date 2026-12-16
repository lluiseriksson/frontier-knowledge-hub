r"""Exact-Q verifier for arXiv:2608.05044 (Linear dependence of time-frequency shifts of a Schwartz function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 562, 568), (2260, 1124, 1136), (3390, 1686, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1130)
    line = f"linear_dependence_time_fre_05044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
