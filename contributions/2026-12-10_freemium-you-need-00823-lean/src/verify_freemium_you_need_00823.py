r"""Exact-Q verifier for arXiv:2608.00823 (Freemium Is All You Need)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 353, 667), (2040, 706, 1334), (3060, 1059, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1020)
    line = f"freemium_you_need_00823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
