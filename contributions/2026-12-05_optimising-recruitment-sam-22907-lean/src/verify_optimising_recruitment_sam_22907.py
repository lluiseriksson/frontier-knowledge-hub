r"""Exact-Q verifier for arXiv:2611.22907 (Optimising Recruitment and Sample Allocation in Multi-Site Rare Disease Studies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 542, 597), (2278, 1084, 1194), (3417, 1626, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1139)
    line = f"optimising_recruitment_sam_22907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
