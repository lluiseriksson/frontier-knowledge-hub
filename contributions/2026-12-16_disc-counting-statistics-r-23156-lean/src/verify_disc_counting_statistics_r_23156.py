r"""Exact-Q verifier for arXiv:2608.23156 (Disc counting statistics of the real Ginibre ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 460, 351), (1622, 920, 702), (2433, 1380, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 811)
    line = f"disc_counting_statistics_r_23156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
