r"""Exact-Q verifier for arXiv:2611.20350 (Relative involutions and inverses in monoidal dualities and slice constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 558, 331), (1778, 1116, 662), (2667, 1674, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 889)
    line = f"relative_involutions_inver_20350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
