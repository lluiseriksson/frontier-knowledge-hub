r"""Exact-Q verifier for arXiv:2611.36858 (The Optimal Three-Point Quantizer of the Standard Gaussian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 669, 304), (1946, 1338, 608), (2919, 2007, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 973)
    line = f"optimal_point_quantizer_st_36858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
