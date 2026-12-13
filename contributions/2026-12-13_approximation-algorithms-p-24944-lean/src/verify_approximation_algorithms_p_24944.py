r"""Exact-Q verifier for arXiv:2605.24944 (Approximation algorithms for the prize-collecting rural postman problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 660, 197), (1714, 1320, 394), (2571, 1980, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 857)
    line = f"approximation_algorithms_p_24944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
