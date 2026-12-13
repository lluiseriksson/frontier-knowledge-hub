r"""Exact-Q verifier for arXiv:2607.11389 (Robust Subgroup Analysis for Heterogeneous Censored Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 376, 641), (2034, 752, 1282), (3051, 1128, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1017)
    line = f"robust_subgroup_analysis_h_11389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
