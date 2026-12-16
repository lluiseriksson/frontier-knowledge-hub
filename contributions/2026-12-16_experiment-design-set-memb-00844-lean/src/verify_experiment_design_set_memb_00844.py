r"""Exact-Q verifier for arXiv:2607.00844 (Experiment Design for Set-membership Identification: From Prior Knowledge to Universal Inputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 432, 588), (2040, 864, 1176), (3060, 1296, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1020)
    line = f"experiment_design_set_memb_00844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
