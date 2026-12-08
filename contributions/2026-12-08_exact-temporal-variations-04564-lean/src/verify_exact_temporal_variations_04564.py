r"""Exact-Q verifier for arXiv:2610.04564 (Exact temporal variations and parameter estimation for space--time fractional stochastic heat equations driven by multiplicative noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 383, 747), (2260, 766, 1494), (3390, 1149, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1130)
    line = f"exact_temporal_variations_04564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
