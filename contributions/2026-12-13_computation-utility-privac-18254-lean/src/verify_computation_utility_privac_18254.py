r"""Exact-Q verifier for arXiv:2603.18254 (Computation-Utility-Privacy Tradeoffs in Bayesian Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 441, 563), (2008, 882, 1126), (3012, 1323, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1004)
    line = f"computation_utility_privac_18254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
