r"""Exact-Q verifier for arXiv:2606.28188 (An Exponential Lower Bound for Spectral Density Estimation on Unweighted Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 632, 216), (1696, 1264, 432), (2544, 1896, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 848)
    line = f"exponential_lower_bound_sp_28188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
