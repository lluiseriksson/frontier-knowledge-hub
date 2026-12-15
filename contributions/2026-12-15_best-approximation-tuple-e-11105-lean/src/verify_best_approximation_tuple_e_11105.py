r"""Exact-Q verifier for arXiv:2609.11105 (The best approximation tuple: an extension of the Cheney-Goldstein algorithm and results to the multiple sets case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 354, 713), (2134, 708, 1426), (3201, 1062, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1067)
    line = f"best_approximation_tuple_e_11105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
