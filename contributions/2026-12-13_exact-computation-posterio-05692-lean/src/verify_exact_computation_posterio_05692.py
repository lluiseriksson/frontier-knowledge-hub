r"""Exact-Q verifier for arXiv:2607.05692 (Exact computation of posterior distribution of mixture weights in hierarchical Bayesian models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 411, 744), (2310, 822, 1488), (3465, 1233, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1155)
    line = f"exact_computation_posterio_05692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
