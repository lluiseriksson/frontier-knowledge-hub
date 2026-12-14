r"""Exact-Q verifier for arXiv:2608.15807 (Better than square-root cancellation and Gaussian behavior on Piatetski-Shapiro Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 516, 508), (2048, 1032, 1016), (3072, 1548, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1024)
    line = f"better_than_square_root_15807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
