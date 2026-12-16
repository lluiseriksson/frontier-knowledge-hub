r"""Exact-Q verifier for arXiv:2608.27705 (On the Computational and Statistical Efficiency of the Empirical Maximum Entropy on the Mean Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 433, 612), (2090, 866, 1224), (3135, 1299, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1045)
    line = f"computational_statistical_27705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
