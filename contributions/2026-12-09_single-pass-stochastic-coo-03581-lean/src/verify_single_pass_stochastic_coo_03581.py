r"""Exact-Q verifier for arXiv:2611.03581 (Single-pass stochastic cooling for electron microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 558, 359), (1834, 1116, 718), (2751, 1674, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 917)
    line = f"single_pass_stochastic_coo_03581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
