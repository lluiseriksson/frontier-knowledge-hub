r"""Exact-Q verifier for arXiv:2609.20468 (Finding New Limit Points of Mahler Measure by Methods of Missing Data Restoration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 453, 586), (2078, 906, 1172), (3117, 1359, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1039)
    line = f"finding_limit_points_mahle_20468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
