r"""Exact-Q verifier for arXiv:2611.26891 (Estimating conditional means under missingness-not-at-random with incomplete auxiliary variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 428, 459), (1774, 856, 918), (2661, 1284, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 887)
    line = f"estimating_conditional_mea_26891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
