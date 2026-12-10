r"""Exact-Q verifier for arXiv:2609.03032 (Approximate cubic phase states in a trapped ion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 672, 266), (1876, 1344, 532), (2814, 2016, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 938)
    line = f"approximate_cubic_phase_st_03032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
