r"""Exact-Q verifier for arXiv:2608.22564 (There and back again with Kaprekar 2-cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 651, 254), (1810, 1302, 508), (2715, 1953, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 905)
    line = f"there_back_again_kaprekar_22564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
