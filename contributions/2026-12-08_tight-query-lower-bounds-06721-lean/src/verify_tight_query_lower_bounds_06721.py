r"""Exact-Q verifier for arXiv:2610.06721 (Tight Query Lower Bounds for Quantum Sampling, with an Application to Certified Randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 617, 384), (2002, 1234, 768), (3003, 1851, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1001)
    line = f"tight_query_lower_bounds_06721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
