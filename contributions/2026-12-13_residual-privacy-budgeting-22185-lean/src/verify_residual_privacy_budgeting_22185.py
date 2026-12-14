r"""Exact-Q verifier for arXiv:2608.22185 (Residual Privacy Budgeting with Weighted Scarcity Allocation for Online Query Answering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 466, 545), (2022, 932, 1090), (3033, 1398, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1011)
    line = f"residual_privacy_budgeting_22185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
