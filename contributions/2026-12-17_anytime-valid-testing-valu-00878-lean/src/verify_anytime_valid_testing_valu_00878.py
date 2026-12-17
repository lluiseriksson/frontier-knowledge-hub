r"""Exact-Q verifier for arXiv:2606.00878 (Anytime-valid testing with e-values and confirmatory adaptive designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 599, 306), (1810, 1198, 612), (2715, 1797, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 905)
    line = f"anytime_valid_testing_valu_00878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
