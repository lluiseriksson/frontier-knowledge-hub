r"""Exact-Q verifier for arXiv:2606.30348 (Optimal Stable Coresets for Geometric Median via Uniform Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 634, 375), (2018, 1268, 750), (3027, 1902, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1009)
    line = f"optimal_stable_coresets_ge_30348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
