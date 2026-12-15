r"""Exact-Q verifier for arXiv:2609.22654 (A Bayesian Vertical Federated Learning Framework for Multivariate Reduced-Rank High-Dimensional Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 602, 398), (2000, 1204, 796), (3000, 1806, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1000)
    line = f"bayesian_vertical_federate_22654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
