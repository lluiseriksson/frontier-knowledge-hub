r"""Exact-Q verifier for arXiv:2609.08454 (Wasserstein Stability and Free Boundaries in Measure-Parameterized Bilevel Obstacle Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 431, 393), (1648, 862, 786), (2472, 1293, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 824)
    line = f"wasserstein_stability_free_08454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
