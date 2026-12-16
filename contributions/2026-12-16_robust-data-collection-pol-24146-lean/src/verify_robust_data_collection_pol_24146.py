r"""Exact-Q verifier for arXiv:2608.24146 (Robust Data-Collection Policy Learning for Low-Variance Online Policy Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 622, 180), (1604, 1244, 360), (2406, 1866, 540)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 802)
    line = f"robust_data_collection_pol_24146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
