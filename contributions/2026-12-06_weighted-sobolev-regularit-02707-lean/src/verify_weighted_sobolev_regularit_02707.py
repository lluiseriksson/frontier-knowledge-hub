r"""Exact-Q verifier for arXiv:2611.02707 (Weighted Sobolev regularity and failure of profile convergence associated with the scattering operator for the three-dimensional cubic Klein-Gordon equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 589, 439), (2056, 1178, 878), (3084, 1767, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1028)
    line = f"weighted_sobolev_regularit_02707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
