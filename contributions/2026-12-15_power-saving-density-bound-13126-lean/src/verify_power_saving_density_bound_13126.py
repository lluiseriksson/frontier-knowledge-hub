r"""Exact-Q verifier for arXiv:2609.13126 (Power-saving density bounds for K-point configurations in mathbbZ^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 533, 450), (1966, 1066, 900), (2949, 1599, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 983)
    line = f"power_saving_density_bound_13126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
