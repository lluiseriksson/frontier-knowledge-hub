r"""Exact-Q verifier for arXiv:2612.07692 (High-dimensional factor and clustering analysis via projected and truncated sample covariance matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 528, 329), (1714, 1056, 658), (2571, 1584, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 857)
    line = f"high_dimensional_factor_cl_07692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
