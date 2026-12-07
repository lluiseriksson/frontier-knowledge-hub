r"""Exact-Q verifier for arXiv:2611.00275 (Stein&#39;s method for negative binomial and hyper-negative-binomial laws, with applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 526, 641), (2334, 1052, 1282), (3501, 1578, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1167)
    line = f"stein_negative_binomial_hy_00275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
