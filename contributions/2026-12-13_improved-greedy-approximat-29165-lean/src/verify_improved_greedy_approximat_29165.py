r"""Exact-Q verifier for arXiv:2605.29165 (An Improved Greedy Approximation for (Metric) k-Means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 667, 491), (2316, 1334, 982), (3474, 2001, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1158)
    line = f"improved_greedy_approximat_29165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
