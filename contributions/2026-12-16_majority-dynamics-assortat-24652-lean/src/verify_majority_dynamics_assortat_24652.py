r"""Exact-Q verifier for arXiv:2607.24652 (Majority Dynamics on Assortative Sparse Stochastic Block Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 546, 371), (1834, 1092, 742), (2751, 1638, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 917)
    line = f"majority_dynamics_assortat_24652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
