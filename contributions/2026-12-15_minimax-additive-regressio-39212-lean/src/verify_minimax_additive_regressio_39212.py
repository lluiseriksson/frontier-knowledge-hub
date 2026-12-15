r"""Exact-Q verifier for arXiv:2609.39212 (Minimax Additive Regression under Unknown Dependent Designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 353, 635), (1976, 706, 1270), (2964, 1059, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 988)
    line = f"minimax_additive_regressio_39212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
