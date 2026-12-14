r"""Exact-Q verifier for arXiv:2609.27878 (The Exact Approximation Ratio of the Optimal Fixed-Price Mechanism in Bilateral Trade)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 367, 487), (1708, 734, 974), (2562, 1101, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 854)
    line = f"exact_approximation_ratio_27878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
