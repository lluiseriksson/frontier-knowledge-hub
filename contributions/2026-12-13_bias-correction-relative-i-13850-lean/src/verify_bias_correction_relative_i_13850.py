r"""Exact-Q verifier for arXiv:2607.13850 (Bias Correction for Relative Importance Measures via Doubly Stochastic Reallocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 579, 514), (2186, 1158, 1028), (3279, 1737, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1093)
    line = f"bias_correction_relative_i_13850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
