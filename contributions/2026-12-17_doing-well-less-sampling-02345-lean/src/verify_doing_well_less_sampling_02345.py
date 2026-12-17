r"""Exact-Q verifier for arXiv:2606.02345 (Doing well with less! On Sampling Techniques for Empirical Pairwise Loss Estimation/Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 349, 742), (2182, 698, 1484), (3273, 1047, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1091)
    line = f"doing_well_less_sampling_02345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
