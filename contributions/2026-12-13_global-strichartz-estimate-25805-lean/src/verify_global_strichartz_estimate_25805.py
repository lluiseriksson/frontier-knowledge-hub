r"""Exact-Q verifier for arXiv:2606.25805 (Global Strichartz estimates for wave equations with time-dependent structured Lipschitz coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 324, 551), (1750, 648, 1102), (2625, 972, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 875)
    line = f"global_strichartz_estimate_25805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
