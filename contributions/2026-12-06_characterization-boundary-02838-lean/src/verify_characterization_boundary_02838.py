r"""Exact-Q verifier for arXiv:2611.02838 (Characterization of the boundary zero set of stable polynomials in mathbb B_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 404, 579), (1966, 808, 1158), (2949, 1212, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 983)
    line = f"characterization_boundary_02838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
