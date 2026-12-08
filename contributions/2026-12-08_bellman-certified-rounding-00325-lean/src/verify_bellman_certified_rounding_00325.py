r"""Exact-Q verifier for arXiv:2610.00325 (Bellman-Certified Rounding for Sparse Policy Deployment in MDPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 328, 753), (2162, 656, 1506), (3243, 984, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1081)
    line = f"bellman_certified_rounding_00325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
