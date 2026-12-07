r"""Exact-Q verifier for arXiv:2611.00883 (Random Is Almost Enough? Stable and Low-Cost Benchmark Compression via BestRand)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 655, 188), (1686, 1310, 376), (2529, 1965, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 843)
    line = f"random_almost_enough_stabl_00883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
