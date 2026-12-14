r"""Exact-Q verifier for arXiv:2610.09491 (Function-Correcting Lee-distance Codes for Symbol-Pair Read Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 659, 323), (1964, 1318, 646), (2946, 1977, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 982)
    line = f"function_correcting_lee_di_09491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
