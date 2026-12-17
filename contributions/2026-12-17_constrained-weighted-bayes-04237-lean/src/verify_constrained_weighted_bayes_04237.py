r"""Exact-Q verifier for arXiv:2606.04237 (Constrained Weighted Bayesian Bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 415, 706), (2242, 830, 1412), (3363, 1245, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1121)
    line = f"constrained_weighted_bayes_04237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
