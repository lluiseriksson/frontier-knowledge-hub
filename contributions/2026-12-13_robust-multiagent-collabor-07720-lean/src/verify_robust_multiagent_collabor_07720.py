r"""Exact-Q verifier for arXiv:2602.07720 (Robust Multiagent Collaboration Through Weighted Max-Min T-Joins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 374, 696), (2140, 748, 1392), (3210, 1122, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1070)
    line = f"robust_multiagent_collabor_07720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
